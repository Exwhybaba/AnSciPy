"""Tests for AnSciPy custom exceptions."""

import pytest

from anscipy.core.exceptions import (
    AnSciPyError,
    ModelApplicabilityError,
    ScientificDomainError,
    UnitError,
    ValidationError,
)


@pytest.mark.parametrize(
    "exception_class",
    [
        ValidationError,
        UnitError,
        ScientificDomainError,
        ModelApplicabilityError,
    ],
)
def test_exception_inheritance(exception_class):
    assert issubclass(exception_class, AnSciPyError)
    assert issubclass(exception_class, ValueError)


def test_scientific_domain_error_inheritance():
    assert issubclass(
        ScientificDomainError,
        ValidationError,
    )


def test_base_exception():
    with pytest.raises(AnSciPyError):
        raise ScientificDomainError("Invalid scientific input")
