"""Tests for carbonate equivalent calcimeter arithmetic."""

import pytest

from anscipy.core.exceptions import ScientificDomainError, ValidationError
from anscipy.laboratory import carbonate_equivalent_from_calcimeter


@pytest.mark.parametrize(
    ("sample_co2_ml", "reference_co2_ml", "sample_mass_g", "expected"),
    [
        (100, 100, 0.5, 100.0),
        (80, 100, 1, 40.0),
        (90, 100, 0.5, 90.0),
        (0, 100, 2, 0.0),
        (120, 150, 3, 13.333333333333334),
    ],
)
def test_calcimeter_carbonate_equivalent(
    sample_co2_ml, reference_co2_ml, sample_mass_g, expected
):
    assert carbonate_equivalent_from_calcimeter(
        sample_co2_ml, reference_co2_ml, sample_mass_g
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("sample_co2_ml", "reference_co2_ml", "sample_mass_g"),
    [(-1, 100, 1), (1, 0, 1), (1, 100, 0)],
)
def test_calcimeter_rejects_invalid_domain_values(
    sample_co2_ml, reference_co2_ml, sample_mass_g
):
    with pytest.raises(ScientificDomainError):
        carbonate_equivalent_from_calcimeter(
            sample_co2_ml, reference_co2_ml, sample_mass_g
        )


def test_calcimeter_rejects_non_finite_values():
    with pytest.raises(ValidationError):
        carbonate_equivalent_from_calcimeter(float("nan"), 100, 1)
