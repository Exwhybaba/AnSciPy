"""Tests for the ISO 6490-1 calcium equation and duplicate rule."""

import pytest

from anscipy.core.exceptions import ScientificDomainError, ValidationError
from anscipy.laboratory import (
    evaluate_iso_6490_duplicates,
    iso_6490_calcium_g_per_kg,
)


@pytest.mark.parametrize(
    ("titre", "concentration", "mass", "aliquot", "expected"),
    [
        (10.00, 0.1000, 5.00, 25.0, 40.08),
        (20.00, 0.1000, 2.50, 50.0, 80.16),
        (7.99, 0.1000, 1.00, 10.0, 400.299),
        (0.0, 0.1000, 5.00, 25.0, 0.0),
        (2.50, 0.0800, 2.00, 40.0, 12.525),
    ],
)
def test_iso_6490_calculation_hand_benchmarks(
    titre, concentration, mass, aliquot, expected
):
    # Expected values independently evaluate 20.04 * V * c / m * (250 / V').
    assert iso_6490_calcium_g_per_kg(
        titre, concentration, mass, aliquot
    ) == pytest.approx(expected, abs=1e-12)


@pytest.mark.parametrize(
    ("argument", "value"),
    [
        ("titre_volume_ml", -0.1),
        ("permanganate_equivalent_concentration_mol_per_l", 0),
        ("sample_mass_g", 0),
        ("aliquot_volume_ml", 0),
        ("aliquot_volume_ml", 250.001),
    ],
)
def test_iso_6490_rejects_invalid_domains(argument, value):
    inputs = {
        "titre_volume_ml": 10,
        "permanganate_equivalent_concentration_mol_per_l": 0.1,
        "sample_mass_g": 5,
        "aliquot_volume_ml": 25,
    }
    inputs[argument] = value
    with pytest.raises(ScientificDomainError):
        iso_6490_calcium_g_per_kg(**inputs)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), True, "10"])
def test_iso_6490_rejects_non_finite_or_non_real_inputs(value):
    with pytest.raises(ValidationError):
        iso_6490_calcium_g_per_kg(value, 0.1, 5, 25)


def test_duplicate_repeatability_below_50_uses_absolute_limit():
    result = evaluate_iso_6490_duplicates(40.0, 41.0)
    assert result.mean_g_per_kg == 40.5
    assert result.difference_g_per_kg == 1.0
    assert result.repeatability_limit_g_per_kg == 1.0
    assert result.repeatability_passed is True
    assert result.reported_calcium_g_per_kg == 41


def test_duplicate_repeatability_failure_does_not_report_compliant_result():
    result = evaluate_iso_6490_duplicates(40.0, 42.01)
    assert result.repeatability_passed is False
    assert result.reported_calcium_g_per_kg is None
    assert result.mean_g_per_kg == pytest.approx(41.005)


def test_duplicate_repeatability_at_50_uses_two_percent_of_mean():
    passed = evaluate_iso_6490_duplicates(49.5, 50.5)
    failed = evaluate_iso_6490_duplicates(49.49, 50.51)
    assert passed.mean_g_per_kg == 50.0
    assert passed.repeatability_limit_g_per_kg == 1.0
    assert passed.repeatability_passed is True
    assert failed.repeatability_passed is False


def test_duplicate_repeatability_at_higher_calcium_uses_relative_limit():
    result = evaluate_iso_6490_duplicates(100.0, 102.0)
    assert result.repeatability_limit_g_per_kg == pytest.approx(2.02)
    assert result.repeatability_passed is True
    assert result.reported_calcium_g_per_kg == 101


def test_duplicate_inputs_must_be_finite_nonnegative_reals():
    with pytest.raises(ScientificDomainError):
        evaluate_iso_6490_duplicates(-1, 1)
    with pytest.raises(ValidationError):
        evaluate_iso_6490_duplicates(1, float("nan"))
