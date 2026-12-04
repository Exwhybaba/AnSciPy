"""Tests for scientific measurement units."""

import pytest
from pint.errors import DimensionalityError

from anscipy.core.units import Q_, ureg


def test_unit_registry():
    """Verify that the shared unit registry exists."""
    assert ureg is not None


def test_mass_conversion():
    """Verify conversion from grams to kilograms."""
    quantity = Q_(2500, "gram")

    result = quantity.to("kilogram")

    assert result.magnitude == pytest.approx(2.5)


def test_energy_conversion():
    """Verify conversion from kilocalories to megajoules."""
    quantity = Q_(1000, "kilocalorie")

    result = quantity.to("megajoule")

    assert result.magnitude == pytest.approx(4.184)


def test_temperature_conversion():
    """Verify conversion from Celsius to Kelvin."""
    quantity = Q_(37, "degC")

    result = quantity.to("kelvin")

    assert result.magnitude == pytest.approx(310.15)


def test_nutrient_concentration():
    """Verify conversion from grams per kilogram to percent."""
    quantity = Q_(200, "gram/kilogram")

    result = quantity.to("percent")

    assert result.magnitude == pytest.approx(20.0)


def test_nutrient_intake():
    """Verify crude protein intake using compatible units."""
    feed_intake = Q_(120, "gram/day")
    protein = Q_(20, "percent")

    result = (feed_intake * protein).to("gram/day")

    assert result.magnitude == pytest.approx(24.0)


def test_incompatible_units():
    """Verify that incompatible conversions are rejected."""
    quantity = Q_(100, "gram")

    with pytest.raises(DimensionalityError):
        quantity.to("meter")
