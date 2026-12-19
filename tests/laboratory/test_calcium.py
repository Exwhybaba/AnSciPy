"""Tests for post-measurement calcium mass-balance calculations."""

import pytest

from anscipy.core.exceptions import ScientificDomainError, UnitError
from anscipy.laboratory import calcium_from_digest


def test_calcium_from_digest_reference_mass_balance():
    # Independent dimensional calculation: 20 mg/L * 0.250 L / 0.0025 kg.
    result = calcium_from_digest(20, "mg/L", 250, "mL", 2.5, "g")
    assert result == pytest.approx(2000)


def test_calcium_blank_and_additional_dilution():
    result = calcium_from_digest(
        22,
        "mg/L",
        250,
        "mL",
        2.5,
        "g",
        blank_concentration=2,
        dilution_factor=2,
    )
    assert result == pytest.approx(4000)


def test_calcium_converts_units_and_reporting_basis():
    result = calcium_from_digest(
        0.02,
        "g/L",
        0.25,
        "liter",
        0.0025,
        "kilogram",
        reporting_basis="dry_matter",
        dry_matter_percent=90,
        output_unit="g/kg",
    )
    assert result == pytest.approx(2.2222222222)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"measured_concentration": -1},
        {"blank_concentration": 21},
        {"dilution_factor": 0.5},
    ],
)
def test_invalid_calcium_domains(kwargs):
    arguments = {
        "measured_concentration": 20,
        "concentration_unit": "mg/L",
        "digest_volume": 250,
        "volume_unit": "mL",
        "sample_mass": 2.5,
        "mass_unit": "g",
    }
    arguments.update(kwargs)
    with pytest.raises(ScientificDomainError):
        calcium_from_digest(**arguments)


def test_dry_matter_basis_requires_dry_matter_value():
    with pytest.raises(ScientificDomainError, match="dry_matter_percent"):
        calcium_from_digest(
            20, "mg/L", 250, "mL", 2.5, "g", reporting_basis="dry_matter"
        )


def test_incompatible_units_are_rejected():
    with pytest.raises(UnitError):
        calcium_from_digest(20, "mg", 250, "mL", 2.5, "g")
