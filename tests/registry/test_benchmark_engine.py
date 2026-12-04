"""Test the defensive scientific benchmark engine."""

import importlib.util
from pathlib import Path

import pytest
import yaml

from anscipy.feeds import (
    ProximateComposition,
    proximate_analysis,
)

ROOT = Path(__file__).resolve().parents[2]

ENGINE_PATH = ROOT / "tests" / "feeds" / "test_benchmarks.py"

SPEC = importlib.util.spec_from_file_location(
    "anscipy_benchmark_engine",
    ENGINE_PATH,
)

engine = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(engine)


@pytest.fixture
def composition():
    """Return a representative feed composition."""
    return proximate_analysis(
        dry_matter_percent=90,
        crude_protein_percent=18,
        ether_extract_percent=4,
        crude_fibre_percent=7,
        ash_percent=6,
    )


@pytest.fixture
def expected_composition():
    """Return independently specified benchmark expectations."""
    return {
        "dry_matter_percent": 90.0,
        "crude_protein_percent": 18.0,
        "ether_extract_percent": 4.0,
        "crude_fibre_percent": 7.0,
        "ash_percent": 6.0,
        "moisture_percent": 10.0,
        "organic_matter_percent": 84.0,
        "nitrogen_free_extract_percent": 55.0,
        "total_carbohydrate_percent": 62.0,
        "composition_total_percent": 100.0,
        "basis": "as_fed",
        "original_dry_matter_percent": 90.0,
    }


@pytest.fixture
def isolated_benchmark_registry(tmp_path, monkeypatch):
    """Redirect benchmark loading to a temporary registry."""
    registry = tmp_path / "registry"
    registry.mkdir()

    monkeypatch.setattr(engine, "REGISTRY", registry)

    return registry


@pytest.fixture
def benchmark_data():
    """Return a minimal valid benchmark registry."""
    return {
        "project": "AnSciPy",
        "schema_version": "1.0",
        "validations": [
            {
                "id": "VAL-D20-0001",
                "function_id": "FN-D20-0001",
                "absolute_tolerance": 1e-10,
                "cases": [
                    {
                        "name": "standard_dry_matter",
                        "inputs": {
                            "original_mass": 100,
                            "dry_mass": 90,
                        },
                        "expected": 90.0,
                    }
                ],
            }
        ],
    }


def write_benchmark_registry(registry, data):
    """Write an isolated benchmark registry."""
    path = registry / "validation.yaml"

    with path.open("w", encoding="utf-8") as file:
        yaml.safe_dump(
            data,
            file,
            sort_keys=False,
        )


# ============================================================
# Numerical validation
# ============================================================


@pytest.mark.parametrize(
    "value",
    [0, 1, -1, 0.5, -0.5, 1e300, -1e300],
)
def test_finite_real_acceptance(value):
    assert engine.is_finite_real(value)


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        None,
        "10",
        [],
        {},
        1 + 2j,
        float("nan"),
        float("inf"),
        float("-inf"),
        pytest.param(10**1000, id="oversized_integer"),
    ],
)
def test_finite_real_rejection(value):
    assert not engine.is_finite_real(value)


@pytest.mark.parametrize(
    "tolerance",
    [0, 1e-10, 0.001, 1, 100],
)
def test_valid_tolerance(tolerance):
    result = engine.validate_benchmark_tolerance(tolerance)

    assert isinstance(result, float)
    assert result == tolerance


@pytest.mark.parametrize(
    "tolerance",
    [
        -1,
        -0.001,
        True,
        False,
        None,
        "0.01",
        [],
        {},
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_tolerance(tolerance):
    with pytest.raises(
        ValueError,
        match="Benchmark tolerance",
    ):
        engine.validate_benchmark_tolerance(tolerance)


# ============================================================
# Scalar benchmark comparisons
# ============================================================


@pytest.mark.parametrize(
    "actual, expected, tolerance",
    [
        (90, 90, 0),
        (0, 0, 0),
        (-10, -10, 0),
        (90.001, 90, 0.01),
        (89.999, 90, 0.01),
        (90.125, 90, 0.125),
        (89.875, 90, 0.125),
        (1e-12, 0, 1e-10),
    ],
)
def test_scalar_benchmark_acceptance(
    actual,
    expected,
    tolerance,
):
    engine.assert_benchmark_result(
        actual,
        expected,
        tolerance,
    )


@pytest.mark.parametrize(
    "actual, expected, tolerance",
    [
        (91, 90, 0.01),
        (89, 90, 0.01),
        (1, 0, 0),
        (90.25, 90, 0.125),
        (89.75, 90, 0.125),
        (1_000_001, 1_000_000, 0.01),
    ],
)
def test_scalar_benchmark_mismatch(
    actual,
    expected,
    tolerance,
):
    with pytest.raises(
        AssertionError,
        match="Scalar benchmark mismatch",
    ):
        engine.assert_benchmark_result(
            actual,
            expected,
            tolerance,
        )


@pytest.mark.parametrize(
    "actual",
    [
        True,
        False,
        None,
        "90",
        [],
        {},
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_scalar_result(actual):
    with pytest.raises(
        AssertionError,
        match="Invalid scalar benchmark result",
    ):
        engine.assert_benchmark_result(
            actual,
            90,
            1e-10,
        )


@pytest.mark.parametrize(
    "expected",
    [
        True,
        False,
        None,
        "90",
        [],
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_scalar_expectation(expected):
    with pytest.raises(
        AssertionError,
        match="Invalid scalar benchmark expectation",
    ):
        engine.assert_benchmark_result(
            90,
            expected,
            1e-10,
        )


def test_infinite_values_do_not_pass():
    with pytest.raises(AssertionError):
        engine.assert_benchmark_result(
            float("inf"),
            float("inf"),
            1e-10,
        )


# ============================================================
# Structured benchmark comparisons
# ============================================================


def test_structured_benchmark_acceptance(
    composition,
    expected_composition,
):
    engine.assert_benchmark_result(
        composition,
        expected_composition,
        1e-10,
    )


def test_structured_benchmark_within_tolerance(
    composition,
    expected_composition,
):
    expected_composition["moisture_percent"] = 10.001

    engine.assert_benchmark_result(
        composition,
        expected_composition,
        0.01,
    )


def test_structured_benchmark_numerical_mismatch(
    composition,
    expected_composition,
):
    expected_composition["moisture_percent"] = 11

    with pytest.raises(
        AssertionError,
        match="Numerical benchmark mismatch",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize(
    "result",
    [90, None, [], {}, "composition"],
)
def test_invalid_structured_result(
    result,
    expected_composition,
):
    with pytest.raises(
        AssertionError,
        match="Expected a ProximateComposition",
    ):
        engine.assert_benchmark_result(
            result,
            expected_composition,
            1e-10,
        )


def test_missing_structured_field(
    composition,
    expected_composition,
):
    del expected_composition["moisture_percent"]

    with pytest.raises(
        AssertionError,
        match="Structured benchmark fields do not match",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


def test_unexpected_structured_field(
    composition,
    expected_composition,
):
    expected_composition["unexpected_field"] = 10

    with pytest.raises(
        AssertionError,
        match="Structured benchmark fields do not match",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        None,
        "10",
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_structured_numerical_expectation(
    composition,
    expected_composition,
    value,
):
    expected_composition["moisture_percent"] = value

    with pytest.raises(
        AssertionError,
        match="Invalid numerical expectation",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize("value", [-1, 101])
def test_structured_percentage_outside_range(
    composition,
    expected_composition,
    value,
):
    expected_composition["moisture_percent"] = value

    with pytest.raises(
        AssertionError,
        match="Expected percentage outside range",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize(
    "value",
    ["wet", "DM", None, True, 100],
)
def test_invalid_expected_reporting_basis(
    composition,
    expected_composition,
    value,
):
    expected_composition["basis"] = value

    with pytest.raises(
        AssertionError,
        match="Invalid expected reporting basis",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


def test_reporting_basis_mismatch(
    composition,
    expected_composition,
):
    expected_composition["basis"] = "dry_matter"

    with pytest.raises(
        AssertionError,
        match="Metadata benchmark mismatch",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize(
    "value",
    [
        True,
        None,
        "10",
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_actual_structured_value(
    composition,
    expected_composition,
    monkeypatch,
    value,
):
    actual = composition.to_dict()
    actual["moisture_percent"] = value

    monkeypatch.setattr(
        ProximateComposition,
        "to_dict",
        lambda self: actual,
    )

    with pytest.raises(
        AssertionError,
        match="Invalid numerical result",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


def test_structured_metadata_type_mismatch(
    composition,
    expected_composition,
    monkeypatch,
):
    actual = composition.to_dict()
    actual["basis"] = True

    monkeypatch.setattr(
        ProximateComposition,
        "to_dict",
        lambda self: actual,
    )

    with pytest.raises(
        AssertionError,
        match="Metadata type mismatch",
    ):
        engine.assert_benchmark_result(
            composition,
            expected_composition,
            1e-10,
        )


@pytest.mark.parametrize(
    "tolerance",
    [-1, True, "0.01", float("inf"), float("nan")],
)
def test_comparator_rejects_invalid_tolerance(
    tolerance,
):
    with pytest.raises(
        ValueError,
        match="Benchmark tolerance",
    ):
        engine.assert_benchmark_result(
            90,
            90,
            tolerance,
        )


# ============================================================
# Benchmark registry loading
# ============================================================


def test_valid_benchmark_loading(
    isolated_benchmark_registry,
    benchmark_data,
):
    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    cases = engine.load_benchmarks()

    assert len(cases) == 1

    function, inputs, expected, tolerance = cases[0].values

    assert function is engine.FUNCTIONS["FN-D20-0001"]
    assert inputs == {
        "original_mass": 100,
        "dry_mass": 90,
    }
    assert expected == 90
    assert tolerance == 1e-10

    engine.assert_benchmark_result(
        function(**inputs),
        expected,
        tolerance,
    )


def test_missing_benchmark_registry(
    isolated_benchmark_registry,
):
    with pytest.raises(FileNotFoundError):
        engine.load_benchmarks()


def test_malformed_benchmark_yaml(
    isolated_benchmark_registry,
):
    path = isolated_benchmark_registry / "validation.yaml"

    path.write_text(
        "validations: [",
        encoding="utf-8",
    )

    with pytest.raises(yaml.YAMLError):
        engine.load_benchmarks()


@pytest.mark.parametrize(
    "data",
    [None, [], "AnSciPy", 100, True],
)
def test_invalid_benchmark_registry_structure(
    isolated_benchmark_registry,
    data,
):
    write_benchmark_registry(
        isolated_benchmark_registry,
        data,
    )

    with pytest.raises(
        ValueError,
        match="Benchmark registry must contain a mapping",
    ):
        engine.load_benchmarks()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "project",
            "AnimalPy",
            "Invalid benchmark registry project",
        ),
        (
            "schema_version",
            "2.0",
            "Unsupported benchmark registry schema version",
        ),
        (
            "validations",
            [],
            "No registered feed benchmarks",
        ),
        (
            "validations",
            None,
            "No registered feed benchmarks",
        ),
        (
            "validations",
            "invalid",
            "No registered feed benchmarks",
        ),
        (
            "validations",
            [None],
            "Invalid benchmark validation record",
        ),
    ],
)
def test_invalid_benchmark_registry_fields(
    isolated_benchmark_registry,
    benchmark_data,
    field,
    value,
    message,
):
    benchmark_data[field] = value

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    with pytest.raises(ValueError, match=message):
        engine.load_benchmarks()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "function_id",
            "FN-D20-9999",
            "No benchmark function registered",
        ),
        (
            "function_id",
            None,
            "No benchmark function registered",
        ),
        (
            "function_id",
            [],
            "No benchmark function registered",
        ),
        (
            "absolute_tolerance",
            -1,
            "Benchmark tolerance",
        ),
        (
            "absolute_tolerance",
            True,
            "Benchmark tolerance",
        ),
        (
            "absolute_tolerance",
            "0.01",
            "Benchmark tolerance",
        ),
        (
            "absolute_tolerance",
            float("inf"),
            "Benchmark tolerance",
        ),
        (
            "id",
            None,
            "Invalid benchmark validation identifier",
        ),
        (
            "id",
            "",
            "Invalid benchmark validation identifier",
        ),
        (
            "cases",
            [],
            "Validation record has no benchmark cases",
        ),
        (
            "cases",
            None,
            "Validation record has no benchmark cases",
        ),
        (
            "cases",
            "invalid",
            "Validation record has no benchmark cases",
        ),
        (
            "cases",
            [None],
            "Invalid benchmark case",
        ),
    ],
)
def test_invalid_benchmark_validation_record(
    isolated_benchmark_registry,
    benchmark_data,
    field,
    value,
    message,
):
    benchmark_data["validations"][0][field] = value

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    with pytest.raises(ValueError, match=message):
        engine.load_benchmarks()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "name",
            "",
            "Invalid benchmark case name",
        ),
        (
            "name",
            None,
            "Invalid benchmark case name",
        ),
        (
            "inputs",
            [],
            "Benchmark inputs must contain a mapping",
        ),
        (
            "inputs",
            None,
            "Benchmark inputs must contain a mapping",
        ),
        (
            "expected",
            True,
            "Invalid scalar benchmark expectation",
        ),
        (
            "expected",
            "90",
            "Invalid scalar benchmark expectation",
        ),
        (
            "expected",
            float("nan"),
            "Invalid scalar benchmark expectation",
        ),
        (
            "expected",
            float("inf"),
            "Invalid scalar benchmark expectation",
        ),
    ],
)
def test_invalid_benchmark_case(
    isolated_benchmark_registry,
    benchmark_data,
    field,
    value,
    message,
):
    benchmark_data["validations"][0]["cases"][0][field] = value

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    with pytest.raises(ValueError, match=message):
        engine.load_benchmarks()


def test_missing_expected_result(
    isolated_benchmark_registry,
    benchmark_data,
):
    del benchmark_data["validations"][0]["cases"][0]["expected"]

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    with pytest.raises(
        ValueError,
        match="Benchmark expected result is missing",
    ):
        engine.load_benchmarks()


def test_duplicate_benchmark_case_identifier(
    isolated_benchmark_registry,
    benchmark_data,
):
    cases = benchmark_data["validations"][0]["cases"]

    cases.append(cases[0].copy())

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    with pytest.raises(
        ValueError,
        match="Duplicate benchmark case identifier",
    ):
        engine.load_benchmarks()


def test_structured_benchmark_loading(
    isolated_benchmark_registry,
    benchmark_data,
    expected_composition,
):
    record = benchmark_data["validations"][0]

    record["id"] = "VAL-D20-0025"
    record["function_id"] = "FN-D20-0025"

    record["cases"] = [
        {
            "name": "structured_composition",
            "inputs": {
                "dry_matter_percent": 90,
                "crude_protein_percent": 18,
                "ether_extract_percent": 4,
                "crude_fibre_percent": 7,
                "ash_percent": 6,
            },
            "expected": expected_composition,
        }
    ]

    write_benchmark_registry(
        isolated_benchmark_registry,
        benchmark_data,
    )

    cases = engine.load_benchmarks()

    assert len(cases) == 1

    function, inputs, expected, tolerance = cases[0].values

    engine.assert_benchmark_result(
        function(**inputs),
        expected,
        tolerance,
    )
