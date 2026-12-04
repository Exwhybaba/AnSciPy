"""Tests for feed proximate analysis calculations."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    dry_matter,
    dry_matter_from_dish,
    moisture_content,
)


@pytest.mark.parametrize(
    "original, dried, expected",
    [
        (100, 88, 88),
        (100, 100, 100),
        (100, 0, 0),
        (5, 4.4, 88),
        (250, 200, 80),
        (1000, 950, 95),
    ],
)
def test_dry_matter(original, dried, expected):
    assert dry_matter(original, dried) == pytest.approx(expected)


@pytest.mark.parametrize(
    "original, dried",
    [
        (0, 0),
        (-100, 50),
        (100, -5),
        (100, 101),
    ],
)
def test_invalid_dry_matter(original, dried):
    with pytest.raises(ScientificDomainError):
        dry_matter(original, dried)


@pytest.mark.parametrize(
    "original, dried",
    [
        (True, 1),
        ("100", 88),
        (100, None),
        (float("nan"), 50),
        (100, float("inf")),
    ],
)
def test_invalid_dry_matter_types(original, dried):
    with pytest.raises(ValidationError):
        dry_matter(original, dried)


@pytest.mark.parametrize(
    "dm, expected",
    [
        (0, 100),
        (25, 75),
        (50, 50),
        (88, 12),
        (100, 0),
    ],
)
def test_moisture_content(dm, expected):
    assert moisture_content(dm) == pytest.approx(expected)


@pytest.mark.parametrize("dm", [-1, 101, 150])
def test_invalid_moisture_content(dm):
    with pytest.raises(ScientificDomainError):
        moisture_content(dm)


@pytest.mark.parametrize(
    "dish, original, dried, expected",
    [
        (30, 35, 34.4, 88),
        (30, 35, 35, 100),
        (30, 35, 30, 0),
        (25, 35, 33, 80),
        (20, 30, 29.5, 95),
    ],
)
def test_dry_matter_from_dish(dish, original, dried, expected):
    result = dry_matter_from_dish(
        dish,
        original,
        dried,
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "dish, original, dried",
    [
        (0, 35, 34),
        (-30, 35, 34),
        (30, 30, 30),
        (30, 25, 25),
        (30, 35, 29),
        (30, 35, 36),
    ],
)
def test_invalid_dish_measurements(dish, original, dried):
    with pytest.raises(ScientificDomainError):
        dry_matter_from_dish(
            dish,
            original,
            dried,
        )


@pytest.mark.parametrize(
    "original, dried",
    [
        (100, 88),
        (250, 200),
        (5, 4.4),
    ],
)
def test_moisture_mass_balance(original, dried):
    dm = dry_matter(original, dried)
    moisture = moisture_content(dm)

    assert dm + moisture == pytest.approx(100)


@pytest.mark.parametrize("factor", [0.001, 1, 1000])
def test_dry_matter_scale_invariance(factor):
    original = 100 * factor
    dried = 88 * factor

    assert dry_matter(original, dried) == pytest.approx(88)


def test_dish_and_net_mass_equivalence():
    direct = dry_matter(5, 4.4)

    laboratory = dry_matter_from_dish(
        30,
        35,
        34.4,
    )

    assert laboratory == pytest.approx(direct)
