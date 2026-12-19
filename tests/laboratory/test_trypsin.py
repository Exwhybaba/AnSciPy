"""Tests for ISO 14902 trypsin assay calculations."""

import math

import pytest

from anscipy.core.exceptions import ScientificDomainError, ValidationError
from anscipy.laboratory import (
    check_trypsin_working_solution,
    trypsin_inhibition_percent,
    trypsin_inhibitor_activity_mg_per_g,
)


@pytest.mark.parametrize(
    ("ar", "abr", "sample", "sample_blank", "expected"),
    [
        (0.40, 0.02, 0.21, 0.02, 50.0),
        (0.50, 0.10, 0.10, 0.10, 100.0),
        (0.50, 0.10, 0.50, 0.10, 0.0),
        (0.50, 0.10, 0.60, 0.10, -25.0),
    ],
)
def test_inhibition_percentage(ar, abr, sample, sample_blank, expected):
    assert trypsin_inhibition_percent(ar, abr, sample, sample_blank) == pytest.approx(
        expected
    )


@pytest.mark.parametrize(
    "values",
    [
        (-0.1, 0, 0, 0),
        (0, 0, 0, 0),
        (0.2, 0.3, 0.1, 0),
    ],
)
def test_inhibition_rejects_negative_absorbance_or_nonpositive_standard(values):
    with pytest.raises(ScientificDomainError):
        trypsin_inhibition_percent(*values)


@pytest.mark.parametrize(
    "value",
    [math.nan, math.inf, True, "0.4"],
)
def test_inhibition_rejects_non_numeric_or_nonfinite_inputs(value):
    with pytest.raises(ValidationError):
        trypsin_inhibition_percent(value, 0.02, 0.22, 0.02)


@pytest.mark.parametrize(
    ("working", "blank", "expected"),
    [
        (0.35, 0.02, True),
        (0.40, 0.02, True),
        (0.45, 0.02, True),
        (0.349, 0.02, False),
        (0.451, 0.02, False),
    ],
)
def test_working_solution_check(working, blank, expected):
    result = check_trypsin_working_solution(working, blank)
    assert result.passed is expected
    assert result.absorbance_difference == pytest.approx(working - blank)


def test_working_solution_check_rejects_negative_absorbance():
    with pytest.raises(ScientificDomainError):
        check_trypsin_working_solution(-0.1, 0)


@pytest.mark.parametrize(
    ("inhibition", "trypsin_mass", "extract_volume", "sample_mass", "expected"),
    [
        (50, 27, 76, 1, 0.5),
        (50, 27, 38, 1, 1.0),
        (25, 27, 75.6, 1, 0.3),
        (50, 27, 76, 2, 0.2),
    ],
)
def test_tia_calculation_and_method_rounding(
    inhibition, trypsin_mass, extract_volume, sample_mass, expected
):
    assert trypsin_inhibitor_activity_mg_per_g(
        inhibition,
        trypsin_mass,
        extract_volume,
        sample_mass,
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"inhibition_percent": -0.1},
        {"inhibition_percent": 100.1},
        {"trypsin_mass_mg": 0},
        {"sample_extract_volume_ml": 0},
        {"sample_mass_g": 0},
    ],
)
def test_invalid_tia_inputs_are_rejected(kwargs):
    arguments = {
        "inhibition_percent": 50,
        "trypsin_mass_mg": 27,
        "sample_extract_volume_ml": 76,
        "sample_mass_g": 1,
    }
    arguments.update(kwargs)
    with pytest.raises(ScientificDomainError):
        trypsin_inhibitor_activity_mg_per_g(**arguments)
