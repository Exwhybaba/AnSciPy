"""Tests for the post-measurement total-phosphorus calculator."""

import pytest

from anscipy.core.exceptions import ScientificDomainError
from anscipy.laboratory import (
    evaluate_total_phosphorus_duplicates,
    total_phosphorus_percent_from_digest,
)


@pytest.mark.parametrize(
    ("concentration", "mass", "volume", "dilution", "expected"),
    [
        (20, 1, 500, 10, 10.0),
        (20, 5, 500, 1, 0.2),
        (40, 2, 500, 2, 2.0),
        (10, 1, 250, 1, 0.25),
    ],
)
def test_total_phosphorus_mass_balance(concentration, mass, volume, dilution, expected):
    assert total_phosphorus_percent_from_digest(
        concentration, mass, digest_volume_ml=volume, dilution_factor=dilution
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"calibrated_concentration_ug_per_ml": -1},
        {"sample_mass_g": 0},
        {"digest_volume_ml": 0},
        {"dilution_factor": 0.5},
        {"calibrated_concentration_ug_per_ml": 2001},
    ],
)
def test_invalid_phosphorus_inputs(kwargs):
    arguments = {
        "calibrated_concentration_ug_per_ml": 20,
        "sample_mass_g": 1,
        "digest_volume_ml": 500,
        "dilution_factor": 1,
    }
    arguments.update(kwargs)
    with pytest.raises(ScientificDomainError):
        total_phosphorus_percent_from_digest(**arguments)


def test_repeatability_rules_below_and_at_five_percent():
    low = evaluate_total_phosphorus_duplicates(1.00, 1.03)
    high = evaluate_total_phosphorus_duplicates(5.00, 5.15)
    assert low.repeatability_passed
    assert high.repeatability_passed
    assert high.limit_unit == "percentage_points"


def test_repeatability_failure_does_not_report_mean():
    result = evaluate_total_phosphorus_duplicates(5.00, 5.16)
    assert not result.repeatability_passed
    assert result.reported_mean_percent is None


def test_invalid_duplicate_results_are_rejected():
    with pytest.raises(ScientificDomainError):
        evaluate_total_phosphorus_duplicates(-0.1, 0.2)
