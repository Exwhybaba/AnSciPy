"""Tests for crude protein estimation."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import crude_protein


@pytest.mark.parametrize(
    "nitrogen, expected",
    [
        (0, 0),
        (1, 6.25),
        (2, 12.5),
        (3.2, 20),
        (7.04, 44),
        (16, 100),
        (46.6, 291.25),
        (100, 625),
    ],
)
def test_crude_protein_default_factor(nitrogen, expected):
    assert crude_protein(nitrogen) == pytest.approx(expected)


@pytest.mark.parametrize(
    "nitrogen, factor, expected",
    [
        (2, 5.70, 11.4),
        (0.5, 6.38, 3.19),
        (4, 5.5, 22),
        (3, 6, 18),
        (0, 5.70, 0),
    ],
)
def test_custom_conversion_factor(
    nitrogen,
    factor,
    expected,
):
    assert crude_protein(
        nitrogen,
        conversion_factor=factor,
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    "nitrogen",
    [-1, -0.01, 100.01, 150],
)
def test_invalid_nitrogen_range(nitrogen):
    with pytest.raises(ScientificDomainError):
        crude_protein(nitrogen)


@pytest.mark.parametrize(
    "nitrogen",
    [
        True,
        False,
        "3.2",
        None,
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_nitrogen_type(nitrogen):
    with pytest.raises(ValidationError):
        crude_protein(nitrogen)


@pytest.mark.parametrize(
    "factor",
    [0, -1, -6.25],
)
def test_invalid_conversion_factor_range(factor):
    with pytest.raises(ScientificDomainError):
        crude_protein(3.2, factor)


@pytest.mark.parametrize(
    "factor",
    [
        True,
        False,
        "6.25",
        None,
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_conversion_factor_type(factor):
    with pytest.raises(ValidationError):
        crude_protein(3.2, factor)


def test_crude_protein_equivalent_above_100():
    result = crude_protein(46.6)

    assert result > 100
    assert result == pytest.approx(291.25)


def test_crude_protein_linearity():
    assert crude_protein(4) == pytest.approx(2 * crude_protein(2))


def test_conversion_factor_consistency():
    nitrogen = 3.2

    assert crude_protein(nitrogen) == pytest.approx(crude_protein(nitrogen, 6.25))


def test_non_finite_calculated_result():
    with pytest.raises(ValidationError):
        crude_protein(100, 1e308)
