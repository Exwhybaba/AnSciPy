"""Execute registered analytical benchmarks."""

from math import isfinite
from numbers import Real
from pathlib import Path

import pytest
import yaml

from anscipy.feeds import (
    ProximateComposition,
    acid_detergent_fibre,
    acid_detergent_lignin,
    as_fed_mass,
    as_fed_to_dry_matter,
    ash_content,
    ash_content_from_crucible,
    cellulose,
    convert_nutrient_basis,
    crude_fibre,
    crude_fibre_from_crucible,
    crude_protein,
    dry_matter,
    dry_matter_from_dish,
    dry_matter_mass,
    dry_matter_to_as_fed,
    ether_extract,
    ether_extract_from_flask,
    hemicellulose,
    moisture_content,
    neutral_detergent_fibre,
    nitrogen_free_extract,
    non_fibre_carbohydrate,
    organic_matter,
    proximate_analysis,
    total_carbohydrate,
)
from anscipy.laboratory import (
    calcium_from_digest,
    carbonate_equivalent_from_calcimeter,
    iso_6490_calcium_g_per_kg,
    total_phosphorus_percent_from_digest,
    trypsin_inhibition_percent,
    trypsin_inhibitor_activity_mg_per_g,
)

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "registry"

FUNCTIONS = {
    "FN-D02-0001": calcium_from_digest,
    "FN-D02-0002": carbonate_equivalent_from_calcimeter,
    "FN-D02-0003": total_phosphorus_percent_from_digest,
    "FN-D02-0004": trypsin_inhibition_percent,
    "FN-D02-0005": trypsin_inhibitor_activity_mg_per_g,
    "FN-D02-0006": iso_6490_calcium_g_per_kg,
    "FN-D20-0001": dry_matter,
    "FN-D20-0002": moisture_content,
    "FN-D20-0003": dry_matter_from_dish,
    "FN-D20-0004": crude_protein,
    "FN-D20-0005": ash_content,
    "FN-D20-0006": ash_content_from_crucible,
    "FN-D20-0007": organic_matter,
    "FN-D20-0008": ether_extract,
    "FN-D20-0009": ether_extract_from_flask,
    "FN-D20-0010": crude_fibre,
    "FN-D20-0011": crude_fibre_from_crucible,
    "FN-D20-0012": nitrogen_free_extract,
    "FN-D20-0013": total_carbohydrate,
    "FN-D20-0014": as_fed_to_dry_matter,
    "FN-D20-0015": dry_matter_to_as_fed,
    "FN-D20-0016": convert_nutrient_basis,
    "FN-D20-0017": dry_matter_mass,
    "FN-D20-0018": as_fed_mass,
    "FN-D20-0019": neutral_detergent_fibre,
    "FN-D20-0020": acid_detergent_fibre,
    "FN-D20-0021": acid_detergent_lignin,
    "FN-D20-0022": hemicellulose,
    "FN-D20-0023": cellulose,
    "FN-D20-0024": non_fibre_carbohydrate,
    "FN-D20-0025": proximate_analysis,
}


def is_finite_real(value):
    """Return whether a value is a finite real numerical scalar."""
    if isinstance(value, bool) or not isinstance(value, Real):
        return False

    try:
        return isfinite(value)
    except (OverflowError, ValueError):
        return False


def validate_benchmark_tolerance(value):
    """Validate and return a benchmark absolute tolerance."""
    if not is_finite_real(value) or value < 0:
        raise ValueError(
            "Benchmark tolerance must be a finite non-negative real number."
        )

    return float(value)


def load_benchmarks():
    """Load and validate registered analytical benchmark cases."""
    path = REGISTRY / "validation.yaml"

    with path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ValueError("Benchmark registry must contain a mapping.")

    if data.get("project") != "AnSciPy":
        raise ValueError("Invalid benchmark registry project.")

    if data.get("schema_version") != "1.0":
        raise ValueError("Unsupported benchmark registry schema version.")

    records = data.get("validations")

    if not isinstance(records, list) or not records:
        raise ValueError("No registered feed benchmarks were found.")

    cases = []
    case_ids = set()

    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Invalid benchmark validation record.")

        function_id = record.get("function_id")

        if not isinstance(function_id, str) or function_id not in FUNCTIONS:
            raise ValueError(f"No benchmark function registered for {function_id}.")

        function = FUNCTIONS[function_id]

        tolerance = validate_benchmark_tolerance(record.get("absolute_tolerance"))

        record_id = record.get("id")

        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError("Invalid benchmark validation identifier.")

        record_cases = record.get("cases")

        if not isinstance(record_cases, list) or not record_cases:
            raise ValueError("Validation record has no benchmark cases.")

        for case in record_cases:
            if not isinstance(case, dict):
                raise ValueError("Invalid benchmark case.")

            name = case.get("name")

            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid benchmark case name.")

            inputs = case.get("inputs")

            if not isinstance(inputs, dict):
                raise ValueError("Benchmark inputs must contain a mapping.")

            if "expected" not in case:
                raise ValueError("Benchmark expected result is missing.")

            expected = case["expected"]

            if not isinstance(expected, dict):
                if not is_finite_real(expected):
                    raise ValueError("Invalid scalar benchmark expectation.")

            case_id = f"{record_id}-{name}"

            if case_id in case_ids:
                raise ValueError(f"Duplicate benchmark case identifier: {case_id}")

            case_ids.add(case_id)

            cases.append(
                pytest.param(
                    function,
                    inputs,
                    expected,
                    tolerance,
                    id=case_id,
                )
            )

    return cases


def assert_benchmark_result(result, expected, tolerance):
    """Compare scalar or structured scientific benchmark results."""
    tolerance = validate_benchmark_tolerance(tolerance)

    if isinstance(expected, dict):
        assert isinstance(result, ProximateComposition), (
            "Expected a ProximateComposition result."
        )

        actual = result.to_dict()

        assert actual.keys() == expected.keys(), (
            "Structured benchmark fields do not match."
        )

        for field, expected_value in expected.items():
            actual_value = actual[field]

            if field == "basis":
                assert expected_value in (
                    "as_fed",
                    "dry_matter",
                ), f"Invalid expected reporting basis: {field}"

                assert type(actual_value) is type(expected_value), (
                    f"Metadata type mismatch: {field}"
                )

                assert actual_value == expected_value, (
                    f"Metadata benchmark mismatch: {field}"
                )

            else:
                assert is_finite_real(expected_value), (
                    f"Invalid numerical expectation: {field}"
                )

                assert is_finite_real(actual_value), (
                    f"Invalid numerical result: {field}"
                )

                assert 0 <= expected_value <= 100, (
                    f"Expected percentage outside range: {field}"
                )

                assert actual_value == pytest.approx(
                    expected_value,
                    abs=tolerance,
                    rel=0,
                ), f"Numerical benchmark mismatch: {field}"

    else:
        assert is_finite_real(expected), "Invalid scalar benchmark expectation."

        assert is_finite_real(result), "Invalid scalar benchmark result."

        assert result == pytest.approx(
            expected,
            abs=tolerance,
            rel=0,
        ), "Scalar benchmark mismatch."


@pytest.mark.parametrize(
    "function, inputs, expected, tolerance",
    load_benchmarks(),
)
def test_registered_benchmark(
    function,
    inputs,
    expected,
    tolerance,
):
    """Compare computed results with registered benchmarks."""
    result = function(**inputs)

    assert_benchmark_result(
        result,
        expected,
        tolerance,
    )
