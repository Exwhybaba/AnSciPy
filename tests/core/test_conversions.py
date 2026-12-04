"""Tests for scientific measurement conversions."""

import pytest

from anscipy.core.conversions import (
    convert_units,
    percentage_to_ppm,
    percentage_to_proportion,
    ppm_to_percentage,
    ppm_to_proportion,
    proportion_to_percentage,
    proportion_to_ppm,
)
from anscipy.core.exceptions import (
    ScientificDomainError,
    UnitError,
    ValidationError,
)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (2500, "gram", "kilogram", 2.5),
        (2.5, "kilogram", "gram", 2500),
        (1000, "kilocalorie", "megajoule", 4.184),
        (3200, "kilocalorie/kg", "megajoule/kg", 13.3888),
        (37, "degC", "kelvin", 310.15),
        (0, "degC", "kelvin", 273.15),
        (-40, "degC", "degF", -40),
        (200, "gram/kg", "percent", 20),
        (1, "milligram/kg", "gram/kg", 0.001),
        (24, "hour", "day", 1),
        (1000, "milliliter", "liter", 1),
        (0, "gram", "kilogram", 0),
    ],
)
def test_unit_conversions(value, from_unit, to_unit, expected):
    result = convert_units(value, from_unit, to_unit)

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "from_unit, to_unit",
    [
        ("gram", "meter"),
        ("unknown_unit_xyz", "gram"),
        ("gram", "unknown_unit_xyz"),
        ("", "gram"),
        ("gram", ""),
        (None, "gram"),
        ("gram", None),
        ("   ", "gram"),
    ],
)
def test_invalid_units(from_unit, to_unit):
    with pytest.raises(UnitError):
        convert_units(100, from_unit, to_unit)


@pytest.mark.parametrize(
    "value",
    [True, "100", None, float("nan"), float("inf")],
)
def test_invalid_conversion_value(value):
    with pytest.raises(ValidationError):
        convert_units(value, "gram", "kilogram")


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (20, 0.2), (100, 1)],
)
def test_percentage_to_proportion(value, expected):
    assert percentage_to_proportion(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (0.2, 20), (1, 100)],
)
def test_proportion_to_percentage(value, expected):
    assert proportion_to_percentage(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (0.002, 2000), (1, 1_000_000)],
)
def test_proportion_to_ppm(value, expected):
    assert proportion_to_ppm(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (2000, 0.002), (1_000_000, 1)],
)
def test_ppm_to_proportion(value, expected):
    assert ppm_to_proportion(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (0.2, 2000), (100, 1_000_000)],
)
def test_percentage_to_ppm(value, expected):
    assert percentage_to_ppm(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, expected",
    [(0, 0), (2000, 0.2), (1_000_000, 100)],
)
def test_ppm_to_percentage(value, expected):
    assert ppm_to_percentage(value) == pytest.approx(expected)


@pytest.mark.parametrize(
    "function, value",
    [
        (percentage_to_proportion, -1),
        (percentage_to_proportion, 101),
        (proportion_to_percentage, -0.1),
        (proportion_to_percentage, 1.1),
        (proportion_to_ppm, -0.1),
        (proportion_to_ppm, 1.1),
        (ppm_to_proportion, -1),
        (ppm_to_proportion, 1_000_001),
        (percentage_to_ppm, 101),
        (ppm_to_percentage, 1_000_001),
    ],
)
def test_invalid_concentrations(function, value):
    with pytest.raises(ScientificDomainError):
        function(value)


@pytest.mark.parametrize("value", [0, 0.01, 20, 55.5, 100])
def test_percentage_round_trip(value):
    result = ppm_to_percentage(percentage_to_ppm(value))

    assert result == pytest.approx(value)


def test_unit_conversion_round_trip():
    kilograms = convert_units(2500, "gram", "kilogram")
    grams = convert_units(kilograms, "kilogram", "gram")

    assert grams == pytest.approx(2500)
