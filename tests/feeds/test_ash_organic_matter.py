"""Tests for crude ash and organic matter calculations."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    ash_content,
    ash_content_from_crucible,
    moisture_content,
    organic_matter,
)


@pytest.mark.parametrize(
    "sample, ash, expected",
    [
        (5, 0.35, 7),
        (100, 8, 8),
        (100, 0, 0),
        (100, 100, 100),
        (250, 25, 10),
        (10, 0.5, 5),
    ],
)
def test_ash_content(sample, ash, expected):
    assert ash_content(sample, ash) == pytest.approx(expected)


@pytest.mark.parametrize(
    "sample, ash",
    [
        (0, 0),
        (-5, 1),
        (5, -1),
        (5, 6),
    ],
)
def test_invalid_ash_masses(sample, ash):
    with pytest.raises(ScientificDomainError):
        ash_content(sample, ash)


@pytest.mark.parametrize(
    "sample, ash",
    [
        (True, 1),
        (5, False),
        ("5", 1),
        (5, None),
        (float("nan"), 1),
        (5, float("inf")),
    ],
)
def test_invalid_ash_types(sample, ash):
    with pytest.raises(ValidationError):
        ash_content(sample, ash)


@pytest.mark.parametrize(
    "crucible, sample, ash, expected",
    [
        (25, 30, 25.35, 7),
        (25, 30, 25, 0),
        (25, 30, 30, 100),
        (30, 40, 31, 10),
        (20, 25, 20.5, 10),
    ],
)
def test_ash_from_crucible(
    crucible,
    sample,
    ash,
    expected,
):
    result = ash_content_from_crucible(
        crucible,
        sample,
        ash,
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "crucible, sample, ash",
    [
        (0, 30, 25),
        (-25, 30, 25),
        (25, 25, 25),
        (25, 20, 20),
        (25, 30, 24),
        (25, 30, 31),
        (25, 30, -1),
    ],
)
def test_invalid_crucible_measurements(
    crucible,
    sample,
    ash,
):
    with pytest.raises(ScientificDomainError):
        ash_content_from_crucible(
            crucible,
            sample,
            ash,
        )


@pytest.mark.parametrize(
    "crucible, sample, ash",
    [
        (True, 30, 25),
        (25, "30", 25),
        (25, 30, None),
        (25, float("nan"), 25),
        (25, 30, float("inf")),
    ],
)
def test_invalid_crucible_types(
    crucible,
    sample,
    ash,
):
    with pytest.raises(ValidationError):
        ash_content_from_crucible(
            crucible,
            sample,
            ash,
        )


@pytest.mark.parametrize(
    "dm, ash, expected",
    [
        (90, 7, 83),
        (100, 8, 92),
        (100, 0, 100),
        (80, 80, 0),
        (0, 0, 0),
        (90, 0, 90),
    ],
)
def test_organic_matter(dm, ash, expected):
    assert organic_matter(dm, ash) == pytest.approx(expected)


@pytest.mark.parametrize(
    "dm, ash",
    [
        (-1, 0),
        (101, 5),
        (90, -1),
        (90, 101),
        (80, 90),
        (0, 1),
    ],
)
def test_invalid_organic_matter(dm, ash):
    with pytest.raises(ScientificDomainError):
        organic_matter(dm, ash)


@pytest.mark.parametrize(
    "dm, ash",
    [
        (True, 5),
        (90, False),
        ("90", 5),
        (90, None),
        (float("nan"), 5),
        (90, float("inf")),
    ],
)
def test_invalid_organic_matter_types(dm, ash):
    with pytest.raises(ValidationError):
        organic_matter(dm, ash)


@pytest.mark.parametrize(
    "dm, ash",
    [
        (90, 7),
        (80, 10),
        (100, 8),
        (0, 0),
    ],
)
def test_feed_mass_balance(dm, ash):
    moisture = moisture_content(dm)
    om = organic_matter(dm, ash)

    assert moisture + ash + om == pytest.approx(100)


@pytest.mark.parametrize(
    "scale",
    [0.001, 1, 1000],
)
def test_ash_scale_invariance(scale):
    result = ash_content(
        5 * scale,
        0.35 * scale,
    )

    assert result == pytest.approx(7)


def test_crucible_net_mass_equivalence():
    net_result = ash_content(5, 0.35)

    crucible_result = ash_content_from_crucible(
        25,
        30,
        25.35,
    )

    assert crucible_result == pytest.approx(net_result)
