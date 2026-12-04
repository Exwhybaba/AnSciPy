"""Execute registered feed science analytical benchmarks."""

from pathlib import Path

import pytest
import yaml

from anscipy.feeds import (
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
    total_carbohydrate,
)

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "registry"

FUNCTIONS = {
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
}


def load_benchmarks():
    """Load registered analytical benchmark cases."""
    path = REGISTRY / "validation.yaml"

    with path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file)

    cases = []

    for record in data["validations"]:
        function_id = record["function_id"]

        if function_id not in FUNCTIONS:
            raise ValueError(f"No benchmark function registered for {function_id}.")

        function = FUNCTIONS[function_id]
        tolerance = float(record["absolute_tolerance"])

        for case in record["cases"]:
            cases.append(
                pytest.param(
                    function,
                    case["inputs"],
                    case["expected"],
                    tolerance,
                    id=f"{record['id']}-{case['name']}",
                )
            )

    if not cases:
        raise ValueError("No registered feed benchmarks were found.")

    return cases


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

    assert result == pytest.approx(
        expected,
        abs=tolerance,
        rel=0,
    )
