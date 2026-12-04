"""Tests for ether extract and crude fibre calculations."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    crude_fibre,
    crude_fibre_from_crucible,
    ether_extract,
    ether_extract_from_flask,
)


@pytest.mark.parametrize(
    "sample, extract, expected",
    [
        (5, 0.25, 5),
        (10, 1.2, 12),
        (100, 8, 8),
        (5, 0, 0),
        (5, 5, 100),
        (250, 10, 4),
    ],
)
def test_ether_extract(sample, extract, expected):
    assert ether_extract(sample, extract) == pytest.approx(expected)


@pytest.mark.parametrize(
    "sample, extract",
    [
        (0, 0),
        (-5, 1),
        (5, -1),
        (5, 6),
    ],
)
def test_invalid_extract_masses(sample, extract):
    with pytest.raises(ScientificDomainError):
        ether_extract(sample, extract)


@pytest.mark.parametrize(
    "sample, extract",
    [
        (True, 1),
        ("5", 1),
        (5, False),
        (5, None),
        (float("nan"), 1),
        (5, float("inf")),
    ],
)
def test_invalid_extract_types(sample, extract):
    with pytest.raises(ValidationError):
        ether_extract(sample, extract)


@pytest.mark.parametrize(
    "sample, flask, combined, expected",
    [
        (5, 50, 50.25, 5),
        (5, 50, 50, 0),
        (5, 50, 55, 100),
        (10, 100, 101.2, 12),
        (20, 40, 41, 5),
    ],
)
def test_extract_from_flask(
    sample,
    flask,
    combined,
    expected,
):
    result = ether_extract_from_flask(
        sample,
        flask,
        combined,
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "sample, flask, combined",
    [
        (0, 50, 50),
        (-5, 50, 50),
        (5, 0, 1),
        (5, -50, 1),
        (5, 50, 0),
        (5, 50, 49),
        (5, 50, 56),
    ],
)
def test_invalid_flask_measurements(
    sample,
    flask,
    combined,
):
    with pytest.raises(ScientificDomainError):
        ether_extract_from_flask(
            sample,
            flask,
            combined,
        )


@pytest.mark.parametrize(
    "sample, flask, combined",
    [
        (True, 50, 50),
        (5, "50", 50),
        (5, 50, None),
        (5, float("nan"), 50),
        (5, 50, float("inf")),
    ],
)
def test_invalid_flask_types(sample, flask, combined):
    with pytest.raises(ValidationError):
        ether_extract_from_flask(
            sample,
            flask,
            combined,
        )


@pytest.mark.parametrize(
    "sample, residue, ash, expected",
    [
        (5, 0.85, 0.15, 14),
        (10, 2, 0.5, 15),
        (5, 0, 0, 0),
        (5, 0.2, 0.2, 0),
        (5, 5, 0, 100),
        (100, 20, 5, 15),
    ],
)
def test_crude_fibre(sample, residue, ash, expected):
    result = crude_fibre(sample, residue, ash)

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "sample, residue, ash",
    [
        (0, 0, 0),
        (-5, 1, 0),
        (5, -1, 0),
        (5, 1, -1),
        (5, 6, 0),
        (5, 1, 2),
    ],
)
def test_invalid_fibre_masses(sample, residue, ash):
    with pytest.raises(ScientificDomainError):
        crude_fibre(sample, residue, ash)


@pytest.mark.parametrize(
    "sample, residue, ash",
    [
        (True, 1, 0),
        (5, "1", 0),
        (5, 1, None),
        (5, float("nan"), 0),
        (5, 1, float("inf")),
    ],
)
def test_invalid_fibre_types(sample, residue, ash):
    with pytest.raises(ValidationError):
        crude_fibre(sample, residue, ash)


@pytest.mark.parametrize(
    "sample, residue, ash, expected",
    [
        (5, 25.85, 25.15, 14),
        (5, 25.2, 25.2, 0),
        (5, 30, 25, 100),
        (10, 32, 30.5, 15),
        (20, 45, 42, 15),
    ],
)
def test_fibre_from_crucible(
    sample,
    residue,
    ash,
    expected,
):
    result = crude_fibre_from_crucible(
        sample,
        residue,
        ash,
    )

    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "sample, residue, ash",
    [
        (0, 25, 25),
        (-5, 25, 25),
        (5, 0, 25),
        (5, 25, 0),
        (5, 25, 26),
        (5, 32, 25),
    ],
)
def test_invalid_fibre_crucible_measurements(
    sample,
    residue,
    ash,
):
    with pytest.raises(ScientificDomainError):
        crude_fibre_from_crucible(
            sample,
            residue,
            ash,
        )


@pytest.mark.parametrize(
    "sample, residue, ash",
    [
        (True, 25, 25),
        (5, "25", 25),
        (5, 25, None),
        (5, float("nan"), 25),
        (5, 25, float("inf")),
    ],
)
def test_invalid_fibre_crucible_types(
    sample,
    residue,
    ash,
):
    with pytest.raises(ValidationError):
        crude_fibre_from_crucible(
            sample,
            residue,
            ash,
        )


@pytest.mark.parametrize("scale", [0.001, 1, 1000])
def test_ether_extract_scale_invariance(scale):
    result = ether_extract(
        5 * scale,
        0.25 * scale,
    )

    assert result == pytest.approx(5)


@pytest.mark.parametrize("scale", [0.001, 1, 1000])
def test_crude_fibre_scale_invariance(scale):
    result = crude_fibre(
        5 * scale,
        0.85 * scale,
        0.15 * scale,
    )

    assert result == pytest.approx(14)


def test_flask_net_mass_equivalence():
    assert ether_extract_from_flask(5, 50, 50.25) == pytest.approx(
        ether_extract(5, 0.25)
    )


def test_crucible_net_fibre_equivalence():
    assert crude_fibre_from_crucible(5, 25.85, 25.15) == pytest.approx(
        crude_fibre(5, 0.85, 0.15)
    )


@pytest.mark.parametrize("tare", [10, 25, 50, 100])
def test_crucible_tare_invariance(tare):
    result = crude_fibre_from_crucible(
        5,
        tare + 0.85,
        tare + 0.15,
    )

    assert result == pytest.approx(14)
