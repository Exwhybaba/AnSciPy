"""Tests for shared scientific constants."""

import pytest

from anscipy.core.constants import (
    AVOGADRO_CONSTANT,
    BOLTZMANN_CONSTANT,
    GAS_CONSTANT,
    GRAMS_PER_KILOGRAM,
    HOURS_PER_DAY,
    JOULES_PER_THERMOCHEMICAL_CALORIE,
    MICROGRAMS_PER_MILLIGRAM,
    MILLIGRAMS_PER_GRAM,
    MINUTES_PER_HOUR,
    PARTS_PER_MILLION_FACTOR,
    PERCENTAGE_FACTOR,
    SECONDS_PER_DAY,
    SECONDS_PER_MINUTE,
    STANDARD_GRAVITY,
)


@pytest.mark.parametrize(
    "constant, unit, expected",
    [
        (AVOGADRO_CONSTANT, "1/mol", 6.02214076e23),
        (BOLTZMANN_CONSTANT, "joule/kelvin", 1.380649e-23),
        (GAS_CONSTANT, "joule/mol/kelvin", 8.31446261815324),
        (STANDARD_GRAVITY, "meter/second**2", 9.80665),
    ],
)
def test_physical_constants(constant, unit, expected):
    result = constant.to(unit)

    assert result.magnitude == pytest.approx(
        expected,
        rel=1e-12,
        abs=0,
    )


@pytest.mark.parametrize(
    "constant, expected",
    [
        (GRAMS_PER_KILOGRAM, 1000),
        (MILLIGRAMS_PER_GRAM, 1000),
        (MICROGRAMS_PER_MILLIGRAM, 1000),
        (JOULES_PER_THERMOCHEMICAL_CALORIE, 4.184),
        (PERCENTAGE_FACTOR, 100),
        (PARTS_PER_MILLION_FACTOR, 1_000_000),
        (SECONDS_PER_MINUTE, 60),
        (MINUTES_PER_HOUR, 60),
        (HOURS_PER_DAY, 24),
        (SECONDS_PER_DAY, 86400),
    ],
)
def test_conversion_constants(constant, expected):
    assert constant == expected


def test_seconds_per_day_consistency():
    assert SECONDS_PER_DAY == (SECONDS_PER_MINUTE * MINUTES_PER_HOUR * HOURS_PER_DAY)
