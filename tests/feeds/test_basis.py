"""Tests for nutrient concentration and feed mass conversions."""

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    as_fed_mass,
    as_fed_to_dry_matter,
    convert_nutrient_basis,
    dry_matter_mass,
    dry_matter_to_as_fed,
)


@pytest.mark.parametrize(
    "concentration, dm, expected",
    [
        (20, 80, 25),
        (8.5, 88, 8.5 / 0.88),
        (2400, 80, 3000),
        (160, 80, 200),
        (10000, 50, 20000),
        (20, 100, 20),
        (0, 80, 0),
        (291.25, 100, 291.25),
    ],
)
def test_as_fed_to_dry_matter(concentration, dm, expected):
    assert as_fed_to_dry_matter(concentration, dm) == pytest.approx(expected)


@pytest.mark.parametrize(
    "concentration, dm, expected",
    [
        (25, 80, 20),
        (48, 90, 43.2),
        (3000, 80, 2400),
        (200, 80, 160),
        (20000, 50, 10000),
        (25, 100, 25),
        (25, 0, 0),
        (0, 80, 0),
    ],
)
def test_dry_matter_to_as_fed(concentration, dm, expected):
    assert dry_matter_to_as_fed(concentration, dm) == pytest.approx(expected)


@pytest.mark.parametrize(
    "concentration, source, target, expected",
    [
        (20, 80, 90, 22.5),
        (22.5, 90, 80, 20),
        (35, 90, 90, 35),
        (20, 80, 0, 0),
        (0, 80, 90, 0),
        (1000, 50, 100, 2000),
        (20, 100, 100, 20),
    ],
)
def test_convert_nutrient_basis(concentration, source, target, expected):
    assert convert_nutrient_basis(concentration, source, target) == pytest.approx(
        expected
    )


@pytest.mark.parametrize(
    "mass, dm, expected",
    [
        (100, 70, 70),
        (500, 20, 100),
        (100, 100, 100),
        (100, 0, 0),
        (0, 80, 0),
        (2.5, 80, 2),
    ],
)
def test_dry_matter_mass(mass, dm, expected):
    assert dry_matter_mass(mass, dm) == pytest.approx(expected)


@pytest.mark.parametrize(
    "mass, dm, expected",
    [
        (70, 70, 100),
        (100, 20, 500),
        (100, 100, 100),
        (0, 80, 0),
        (10, 5, 200),
        (2, 80, 2.5),
    ],
)
def test_as_fed_mass(mass, dm, expected):
    assert as_fed_mass(mass, dm) == pytest.approx(expected)


@pytest.mark.parametrize(
    "function, inputs",
    [
        (as_fed_to_dry_matter, (-1, 80)),
        (as_fed_to_dry_matter, (20, 0)),
        (as_fed_to_dry_matter, (20, -1)),
        (as_fed_to_dry_matter, (20, 101)),
        (dry_matter_to_as_fed, (-1, 80)),
        (dry_matter_to_as_fed, (20, -1)),
        (dry_matter_to_as_fed, (20, 101)),
        (convert_nutrient_basis, (-1, 80, 90)),
        (convert_nutrient_basis, (20, 0, 90)),
        (convert_nutrient_basis, (20, -1, 90)),
        (convert_nutrient_basis, (20, 101, 90)),
        (convert_nutrient_basis, (20, 80, -1)),
        (convert_nutrient_basis, (20, 80, 101)),
        (convert_nutrient_basis, (0, 0, 0)),
        (dry_matter_mass, (-1, 80)),
        (dry_matter_mass, (100, -1)),
        (dry_matter_mass, (100, 101)),
        (as_fed_mass, (-1, 80)),
        (as_fed_mass, (100, 0)),
        (as_fed_mass, (100, -1)),
        (as_fed_mass, (100, 101)),
        (as_fed_mass, (0, 0)),
    ],
)
def test_invalid_scientific_domains(function, inputs):
    with pytest.raises(ScientificDomainError):
        function(*inputs)


@pytest.mark.parametrize(
    "function, inputs",
    [
        (as_fed_to_dry_matter, (20, 80)),
        (dry_matter_to_as_fed, (25, 80)),
        (convert_nutrient_basis, (20, 80, 90)),
        (dry_matter_mass, (100, 80)),
        (as_fed_mass, (80, 80)),
    ],
)
@pytest.mark.parametrize(
    "invalid",
    [
        True,
        False,
        None,
        "20",
        float("nan"),
        float("inf"),
        float("-inf"),
        [],
    ],
)
def test_invalid_input_types(function, inputs, invalid):
    for index in range(len(inputs)):
        arguments = list(inputs)
        arguments[index] = invalid

        with pytest.raises(ValidationError):
            function(*arguments)


@pytest.mark.parametrize(
    "concentration, dm",
    [
        (20, 80),
        (8.5, 88),
        (2400, 90),
        (10000, 50),
        (0, 80),
        (35, 100),
    ],
)
def test_concentration_round_trip(concentration, dm):
    dry_basis = as_fed_to_dry_matter(concentration, dm)

    restored = dry_matter_to_as_fed(dry_basis, dm)

    assert restored == pytest.approx(concentration)


@pytest.mark.parametrize(
    "mass, dm",
    [
        (100, 80),
        (500, 20),
        (10, 5),
        (100, 100),
        (0, 90),
    ],
)
def test_mass_round_trip(mass, dm):
    dry_mass = dry_matter_mass(mass, dm)

    restored = as_fed_mass(dry_mass, dm)

    assert restored == pytest.approx(mass)


@pytest.mark.parametrize(
    "concentration, source, intermediate, target",
    [
        (20, 80, 100, 90),
        (35, 90, 70, 100),
        (2400, 80, 100, 50),
        (0, 80, 90, 100),
    ],
)
def test_transitive_basis_conversion(concentration, source, intermediate, target):
    intermediate_value = convert_nutrient_basis(concentration, source, intermediate)

    sequential = convert_nutrient_basis(intermediate_value, intermediate, target)

    direct = convert_nutrient_basis(concentration, source, target)

    assert sequential == pytest.approx(direct)


@pytest.mark.parametrize(
    "feed_mass, concentration, source, target",
    [
        (100, 20, 80, 90),
        (500, 10, 20, 100),
        (1000, 25, 90, 80),
        (50, 0, 70, 100),
    ],
)
def test_constituent_mass_conservation(feed_mass, concentration, source, target):
    original_dry_mass = dry_matter_mass(feed_mass, source)

    target_feed_mass = as_fed_mass(original_dry_mass, target)

    target_concentration = convert_nutrient_basis(concentration, source, target)

    original_constituent = feed_mass * concentration / 100

    target_constituent = target_feed_mass * target_concentration / 100

    assert target_constituent == pytest.approx(original_constituent)


@pytest.mark.parametrize(
    "function, inputs",
    [
        (as_fed_to_dry_matter, (1e308, 1)),
        (convert_nutrient_basis, (1e308, 1, 100)),
        (as_fed_mass, (1e308, 1)),
    ],
)
def test_non_finite_calculated_result(function, inputs):
    with pytest.raises(ValidationError):
        function(*inputs)


def test_zero_concentration_with_tiny_source():
    assert convert_nutrient_basis(0, 1e-310, 100) == 0.0


def test_zero_mass_with_tiny_dry_matter():
    assert as_fed_mass(0, 1e-310) == 0.0


def test_zero_target_with_tiny_source():
    assert convert_nutrient_basis(20, 1e-310, 0) == 0.0
