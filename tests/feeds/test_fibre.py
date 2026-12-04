"""Tests for detergent fibre analysis and carbohydrate estimation."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    acid_detergent_fibre,
    acid_detergent_lignin,
    as_fed_to_dry_matter,
    cellulose,
    dry_matter_to_as_fed,
    hemicellulose,
    neutral_detergent_fibre,
    non_fibre_carbohydrate,
)

INVALID_NUMERIC = [
    True,
    False,
    None,
    "10",
    [],
    float("nan"),
    float("inf"),
    float("-inf"),
]

INVALID_PERCENTAGES = [
    *INVALID_NUMERIC,
    -1,
    101,
]

GRAVIMETRIC_FUNCTIONS = [
    neutral_detergent_fibre,
    acid_detergent_fibre,
]

DIFFERENCE_FUNCTIONS = [
    hemicellulose,
    cellulose,
]


# Neutral and acid detergent fibre


@pytest.mark.parametrize("function", GRAVIMETRIC_FUNCTIONS)
@pytest.mark.parametrize(
    "sample,residue,expected",
    [
        (1, 0.4, 40),
        (2, 0.5, 25),
        (1, 0, 0),
        (1, 1, 100),
        (1000, 400, 40),
        (0.001, 0.0004, 40),
    ],
)
def test_gravimetric_fibre(function, sample, residue, expected):
    assert function(sample, residue) == pytest.approx(expected)


@pytest.mark.parametrize("function", GRAVIMETRIC_FUNCTIONS)
@pytest.mark.parametrize("value", INVALID_NUMERIC + [0, -1])
def test_gravimetric_invalid_sample(function, value):
    with pytest.raises(ValidationError):
        function(value, 0.1)


@pytest.mark.parametrize("function", GRAVIMETRIC_FUNCTIONS)
@pytest.mark.parametrize("value", INVALID_NUMERIC + [-1])
def test_gravimetric_invalid_residue(function, value):
    with pytest.raises(ValidationError):
        function(1, value)


@pytest.mark.parametrize("function", GRAVIMETRIC_FUNCTIONS)
def test_gravimetric_residue_exceeds_sample(function):
    with pytest.raises(
        ScientificDomainError,
        match="corrected_residue_mass must not exceed",
    ):
        function(1, 1.1)


# Acid detergent lignin


@pytest.mark.parametrize(
    "sample,residue,ash,expected",
    [
        (1, 0.07, 0.02, 5),
        (2, 0.3, 0.1, 10),
        (1, 0.1, 0, 10),
        (1, 0.1, 0.1, 0),
        (1, 0, 0, 0),
        (1, 1, 0, 100),
        (1000, 70, 20, 5),
    ],
)
def test_acid_detergent_lignin(sample, residue, ash, expected):
    result = acid_detergent_lignin(sample, residue, ash)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("value", INVALID_NUMERIC + [0, -1])
def test_adl_invalid_sample(value):
    with pytest.raises(ValidationError):
        acid_detergent_lignin(value, 0.1, 0.02)


@pytest.mark.parametrize("value", INVALID_NUMERIC + [-1])
def test_adl_invalid_residue(value):
    with pytest.raises(ValidationError):
        acid_detergent_lignin(1, value, 0.02)


@pytest.mark.parametrize("value", INVALID_NUMERIC + [-1])
def test_adl_invalid_ash(value):
    with pytest.raises(ValidationError):
        acid_detergent_lignin(1, 0.1, value)


def test_adl_residue_exceeds_sample():
    with pytest.raises(
        ScientificDomainError,
        match="dry_residue_mass must not exceed",
    ):
        acid_detergent_lignin(1, 1.1, 0.1)


def test_adl_ash_exceeds_residue():
    with pytest.raises(
        ScientificDomainError,
        match="ash_mass must not exceed",
    ):
        acid_detergent_lignin(1, 0.05, 0.08)


# Hemicellulose and cellulose


@pytest.mark.parametrize("function", DIFFERENCE_FUNCTIONS)
@pytest.mark.parametrize(
    "first,second,expected",
    [
        (40, 25, 15),
        (60, 35, 25),
        (40, 40, 0),
        (0, 0, 0),
        (100, 0, 100),
        (45.5, 28.2, 17.3),
    ],
)
def test_fibre_difference(function, first, second, expected):
    assert function(first, second) == pytest.approx(expected)


@pytest.mark.parametrize("function", DIFFERENCE_FUNCTIONS)
@pytest.mark.parametrize("value", INVALID_PERCENTAGES)
def test_fibre_difference_invalid_first(function, value):
    with pytest.raises(ValidationError):
        function(value, 10)


@pytest.mark.parametrize("function", DIFFERENCE_FUNCTIONS)
@pytest.mark.parametrize("value", INVALID_PERCENTAGES)
def test_fibre_difference_invalid_second(function, value):
    with pytest.raises(ValidationError):
        function(40, value)


@pytest.mark.parametrize("function", DIFFERENCE_FUNCTIONS)
def test_inconsistent_fibre_fractions(function):
    with pytest.raises(ScientificDomainError):
        function(20, 30)


# Non-fibre carbohydrate


@pytest.mark.parametrize(
    "dm,cp,ee,ash,ndf,ndicp,expected",
    [
        (100, 18, 4, 8, 40, 0, 30),
        (100, 18, 4, 8, 40, 3, 33),
        (90, 16.2, 3.6, 7.2, 36, 2.7, 29.7),
        (100, 20, 10, 10, 60, 0, 0),
        (100, 0, 0, 0, 0, 0, 100),
        (0, 0, 0, 0, 0, 0, 0),
        (100, 20, 5, 5, 40, 20, 50),
        (100, 30, 5, 5, 20, 20, 60),
    ],
)
def test_non_fibre_carbohydrate(dm, cp, ee, ash, ndf, ndicp, expected):
    result = non_fibre_carbohydrate(dm, cp, ee, ash, ndf, ndicp)
    assert result == pytest.approx(expected)


def test_nfc_default_protein_correction():
    assert non_fibre_carbohydrate(100, 18, 4, 8, 40) == pytest.approx(30)


@pytest.mark.parametrize(
    "parameter",
    [
        "dry_matter_percent",
        "crude_protein_percent",
        "ether_extract_percent",
        "ash_percent",
        "ndf_percent",
        "ndicp_percent",
    ],
)
@pytest.mark.parametrize("value", INVALID_PERCENTAGES)
def test_nfc_invalid_inputs(parameter, value):
    inputs = {
        "dry_matter_percent": 100,
        "crude_protein_percent": 18,
        "ether_extract_percent": 4,
        "ash_percent": 8,
        "ndf_percent": 40,
        "ndicp_percent": 3,
    }

    inputs[parameter] = value

    with pytest.raises(ValidationError):
        non_fibre_carbohydrate(**inputs)


@pytest.mark.parametrize(
    "parameter",
    [
        "crude_protein_percent",
        "ether_extract_percent",
        "ash_percent",
        "ndf_percent",
    ],
)
def test_nfc_component_exceeds_dry_matter(parameter):
    inputs = {
        "dry_matter_percent": 50,
        "crude_protein_percent": 10,
        "ether_extract_percent": 2,
        "ash_percent": 3,
        "ndf_percent": 20,
        "ndicp_percent": 0,
    }

    inputs[parameter] = 60

    with pytest.raises(
        ScientificDomainError,
        match="Individual composition percentages",
    ):
        non_fibre_carbohydrate(**inputs)


def test_nfc_ndicp_exceeds_ndf():
    with pytest.raises(
        ScientificDomainError,
        match="ndicp_percent must not exceed ndf_percent",
    ):
        non_fibre_carbohydrate(100, 20, 4, 8, 10, 11)


def test_nfc_ndicp_exceeds_crude_protein():
    with pytest.raises(
        ScientificDomainError,
        match="ndicp_percent must not exceed crude_protein_percent",
    ):
        non_fibre_carbohydrate(100, 10, 4, 8, 40, 11)


def test_nfc_corrected_composition_exceeds_dry_matter():
    with pytest.raises(
        ScientificDomainError,
        match="corrected composition must not exceed",
    ):
        non_fibre_carbohydrate(100, 40, 20, 10, 50)


def test_nfc_small_negative_rounding_remainder():
    result = non_fibre_carbohydrate(100, 20, 10, 10, 60 + 1e-13)

    assert result == 0.0


def test_nfc_negative_remainder_beyond_tolerance():
    with pytest.raises(ScientificDomainError):
        non_fibre_carbohydrate(100, 20, 10, 10, 60 + 1e-9)


# Scientific consistency and integration


@pytest.mark.parametrize(
    "ndf,adf,adl",
    [
        (60, 35, 6),
        (40, 25, 5),
        (50, 30, 10),
        (0, 0, 0),
    ],
)
def test_fibre_fraction_balance(ndf, adf, adl):
    hemi = hemicellulose(ndf, adf)
    cell = cellulose(adf, adl)

    assert hemi + cell + adl == pytest.approx(ndf)


def test_nfc_composition_balance():
    dm = 100
    cp = 18
    ee = 4
    ash = 8
    ndf = 40
    ndicp = 3

    nfc = non_fibre_carbohydrate(dm, cp, ee, ash, ndf, ndicp)

    total = cp + ee + ash + ndf - ndicp + nfc

    assert total == pytest.approx(dm)


@pytest.mark.parametrize("dm", [20, 50, 80, 90, 100])
def test_nfc_reporting_basis_consistency(dm):
    dry_basis_components = [18, 4, 8, 40, 3]

    as_fed_components = [
        dry_matter_to_as_fed(value, dm) for value in dry_basis_components
    ]

    nfc_dry_basis = non_fibre_carbohydrate(100, *dry_basis_components)

    nfc_as_fed = non_fibre_carbohydrate(dm, *as_fed_components)

    converted = as_fed_to_dry_matter(nfc_as_fed, dm)

    assert converted == pytest.approx(nfc_dry_basis)


def test_integrated_forage_analysis():
    ndf = neutral_detergent_fibre(1, 0.6)
    adf = acid_detergent_fibre(1, 0.35)
    adl = acid_detergent_lignin(1, 0.08, 0.02)

    assert ndf == pytest.approx(60)
    assert adf == pytest.approx(35)
    assert adl == pytest.approx(6)

    assert hemicellulose(ndf, adf) == pytest.approx(25)
    assert cellulose(adf, adl) == pytest.approx(29)

    nfc = non_fibre_carbohydrate(100, 12, 3, 8, ndf, 2)

    assert nfc == pytest.approx(19)
