"""Tests for carbohydrate estimation by difference."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    moisture_content,
    nitrogen_free_extract,
    organic_matter,
    total_carbohydrate,
)


@pytest.mark.parametrize(
    "dm, cp, ee, cf, ash, expected",
    [
        (90, 20, 5, 14, 7, 44),
        (100, 20, 5, 14, 7, 54),
        (90, 40, 20, 20, 10, 0),
        (100, 0, 0, 0, 0, 100),
        (0, 0, 0, 0, 0, 0),
        (85, 15, 4, 10, 6, 50),
    ],
)
def test_nitrogen_free_extract(dm, cp, ee, cf, ash, expected):
    result = nitrogen_free_extract(dm, cp, ee, cf, ash)

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "dm, cp, ee, ash, expected",
    [
        (90, 20, 5, 7, 58),
        (100, 20, 5, 7, 68),
        (90, 50, 30, 10, 0),
        (100, 0, 0, 0, 100),
        (0, 0, 0, 0, 0),
        (85, 15, 4, 6, 60),
    ],
)
def test_total_carbohydrate(dm, cp, ee, ash, expected):
    result = total_carbohydrate(dm, cp, ee, ash)

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "inputs",
    [
        (-1, 20, 5, 14, 7),
        (101, 20, 5, 14, 7),
        (90, -1, 5, 14, 7),
        (90, 101, 5, 14, 7),
        (90, 20, -1, 14, 7),
        (90, 20, 101, 14, 7),
        (90, 20, 5, -1, 7),
        (90, 20, 5, 101, 7),
        (90, 20, 5, 14, -1),
        (90, 20, 5, 14, 101),
    ],
)
def test_invalid_nfe_percentages(inputs):
    with pytest.raises(ScientificDomainError):
        nitrogen_free_extract(*inputs)


@pytest.mark.parametrize(
    "inputs",
    [
        (-1, 20, 5, 7),
        (101, 20, 5, 7),
        (90, -1, 5, 7),
        (90, 101, 5, 7),
        (90, 20, -1, 7),
        (90, 20, 101, 7),
        (90, 20, 5, -1),
        (90, 20, 5, 101),
    ],
)
def test_invalid_carbohydrate_percentages(inputs):
    with pytest.raises(ScientificDomainError):
        total_carbohydrate(*inputs)


@pytest.mark.parametrize(
    "inputs",
    [
        (True, 20, 5, 14, 7),
        (90, "20", 5, 14, 7),
        (90, 20, None, 14, 7),
        (90, 20, 5, float("nan"), 7),
        (90, 20, 5, 14, float("inf")),
    ],
)
def test_invalid_nfe_types(inputs):
    with pytest.raises(ValidationError):
        nitrogen_free_extract(*inputs)


@pytest.mark.parametrize(
    "inputs",
    [
        (True, 20, 5, 7),
        (90, "20", 5, 7),
        (90, 20, None, 7),
        (90, 20, 5, float("nan")),
        (90, 20, float("inf"), 7),
    ],
)
def test_invalid_carbohydrate_types(inputs):
    with pytest.raises(ValidationError):
        total_carbohydrate(*inputs)


@pytest.mark.parametrize(
    "inputs",
    [
        (90, 50, 20, 20, 10),
        (0, 1, 0, 0, 0),
        (50, 20, 10, 15, 10),
    ],
)
def test_inconsistent_nfe_composition(inputs):
    with pytest.raises(ScientificDomainError):
        nitrogen_free_extract(*inputs)


@pytest.mark.parametrize(
    "inputs",
    [
        (90, 60, 30, 10),
        (0, 1, 0, 0),
        (50, 30, 15, 10),
    ],
)
def test_inconsistent_carbohydrate_composition(inputs):
    with pytest.raises(ScientificDomainError):
        total_carbohydrate(*inputs)


def test_nfe_floating_point_boundary():
    result = nitrogen_free_extract(0.3, 0.1, 0.2, 0, 0)

    assert result == 0.0


def test_carbohydrate_floating_point_boundary():
    result = total_carbohydrate(0.3, 0.1, 0.2, 0)

    assert result == 0.0


@pytest.mark.parametrize(
    "dm, cp, ee, cf, ash",
    [
        (90, 20, 5, 14, 7),
        (100, 20, 5, 14, 7),
        (85, 15, 4, 10, 6),
        (90, 40, 20, 20, 10),
        (0, 0, 0, 0, 0),
    ],
)
def test_carbohydrate_identity(dm, cp, ee, cf, ash):
    nfe = nitrogen_free_extract(dm, cp, ee, cf, ash)

    carbohydrate = total_carbohydrate(dm, cp, ee, ash)

    assert carbohydrate == pytest.approx(cf + nfe)


@pytest.mark.parametrize(
    "dm, cp, ee, cf, ash",
    [
        (90, 20, 5, 14, 7),
        (100, 20, 5, 14, 7),
        (85, 15, 4, 10, 6),
        (0, 0, 0, 0, 0),
    ],
)
def test_proximate_mass_balance(dm, cp, ee, cf, ash):
    moisture = moisture_content(dm)

    nfe = nitrogen_free_extract(dm, cp, ee, cf, ash)

    total = moisture + cp + ee + cf + ash + nfe

    assert total == pytest.approx(100)


@pytest.mark.parametrize(
    "dm, cp, ee, ash",
    [
        (90, 20, 5, 7),
        (100, 20, 5, 7),
        (85, 15, 4, 6),
        (0, 0, 0, 0),
    ],
)
def test_organic_matter_identity(dm, cp, ee, ash):
    om = organic_matter(dm, ash)

    carbohydrate = total_carbohydrate(dm, cp, ee, ash)

    assert om == pytest.approx(cp + ee + carbohydrate)


def test_nfe_rejects_protein_equivalent():
    with pytest.raises(ScientificDomainError):
        nitrogen_free_extract(100, 291.25, 0, 0, 0)


def test_carbohydrate_rejects_protein_equivalent():
    with pytest.raises(ScientificDomainError):
        total_carbohydrate(100, 291.25, 0, 0)


def test_nfe_rejects_material_negative_remainder():
    with pytest.raises(ScientificDomainError):
        nitrogen_free_extract(0.3, 0.1, 0.200000001, 0, 0)


def test_carbohydrate_rejects_material_negative_remainder():
    with pytest.raises(ScientificDomainError):
        total_carbohydrate(0.3, 0.1, 0.200000001, 0)


def test_nfe_reporting_basis_consistency():
    as_fed = nitrogen_free_extract(90, 20, 5, 14, 7)

    factor = 100 / 90

    dry_basis = nitrogen_free_extract(
        100,
        20 * factor,
        5 * factor,
        14 * factor,
        7 * factor,
    )

    assert dry_basis == pytest.approx(as_fed * factor)


def test_carbohydrate_reporting_basis_consistency():
    as_fed = total_carbohydrate(90, 20, 5, 7)

    factor = 100 / 90

    dry_basis = total_carbohydrate(
        100,
        20 * factor,
        5 * factor,
        7 * factor,
    )

    assert dry_basis == pytest.approx(as_fed * factor)
