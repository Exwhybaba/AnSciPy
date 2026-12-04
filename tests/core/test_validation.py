"""Tests for scientific input validation."""

import numpy as np
import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
    validate_positive,
    validate_proportion,
    validate_range,
)


@pytest.mark.parametrize(
    "value",
    [10, 2.5, 0, -5, np.float64(2.5), np.int64(10)],
)
def test_valid_numeric(value):
    assert validate_numeric(value) == float(value)


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        "10",
        None,
        [],
        2 + 3j,
        float("nan"),
        float("inf"),
        float("-inf"),
        10**1000,
    ],
)
def test_invalid_numeric(value):
    with pytest.raises(ValidationError):
        validate_numeric(value)


@pytest.mark.parametrize("value", [1, 2.5, 100])
def test_positive_values(value):
    assert validate_positive(value) == float(value)


@pytest.mark.parametrize("value", [0, -1, -25])
def test_invalid_positive_values(value):
    with pytest.raises(ScientificDomainError):
        validate_positive(value)


@pytest.mark.parametrize("value", [0, 1, 25.5])
def test_non_negative_values(value):
    assert validate_non_negative(value) == float(value)


def test_invalid_non_negative_value():
    with pytest.raises(ScientificDomainError):
        validate_non_negative(-1)


@pytest.mark.parametrize("value", [0, 25, 50, 100])
def test_valid_percentage(value):
    assert validate_percentage(value) == float(value)


@pytest.mark.parametrize("value", [-1, 100.1, 150])
def test_invalid_percentage(value):
    with pytest.raises(ScientificDomainError):
        validate_percentage(value)


@pytest.mark.parametrize("value", [0, 0.35, 0.75, 1])
def test_valid_proportion(value):
    assert validate_proportion(value) == float(value)


@pytest.mark.parametrize("value", [-0.1, 1.1, 35])
def test_invalid_proportion(value):
    with pytest.raises(ScientificDomainError):
        validate_proportion(value)


@pytest.mark.parametrize("value", [10, 15, 20])
def test_valid_range(value):
    assert validate_range(value, 10, 20) == float(value)


@pytest.mark.parametrize("value", [9, 21])
def test_invalid_range(value):
    with pytest.raises(ScientificDomainError):
        validate_range(value, 10, 20)


def test_invalid_range_boundaries():
    with pytest.raises(ValidationError):
        validate_range(15, 20, 10)


def test_parameter_name_in_error():
    with pytest.raises(
        ScientificDomainError,
        match="body_weight",
    ):
        validate_positive(-25, "body_weight")
