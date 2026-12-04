"""Reusable scientific input validation functions."""

import math
from numbers import Real

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)


def validate_numeric(
    value: Real,
    name: str = "value",
) -> float:
    """Validate that a value is a finite real number."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValidationError(f"{name} must be a real number.")

    try:
        result = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValidationError(
            f"{name} cannot be represented as a finite float."
        ) from exc

    if not math.isfinite(result):
        raise ValidationError(f"{name} must be finite.")

    return result


def validate_positive(
    value: Real,
    name: str = "value",
) -> float:
    """Validate that a value is strictly greater than zero."""
    result = validate_numeric(value, name)

    if result <= 0:
        raise ScientificDomainError(f"{name} must be greater than zero.")

    return result


def validate_non_negative(
    value: Real,
    name: str = "value",
) -> float:
    """Validate that a value is greater than or equal to zero."""
    result = validate_numeric(value, name)

    if result < 0:
        raise ScientificDomainError(f"{name} must be greater than or equal to zero.")

    return result


def validate_range(
    value: Real,
    minimum: Real,
    maximum: Real,
    name: str = "value",
) -> float:
    """Validate a value against an inclusive numerical range."""
    result = validate_numeric(value, name)
    lower = validate_numeric(minimum, "minimum")
    upper = validate_numeric(maximum, "maximum")

    if lower > upper:
        raise ValidationError("minimum must not exceed maximum.")

    if not lower <= result <= upper:
        raise ScientificDomainError(f"{name} must be between {lower} and {upper}.")

    return result


def validate_percentage(
    value: Real,
    name: str = "percentage",
) -> float:
    """Validate a percentage between 0 and 100."""
    return validate_range(value, 0, 100, name)


def validate_proportion(
    value: Real,
    name: str = "proportion",
) -> float:
    """Validate a proportion between 0 and 1."""
    return validate_range(value, 0, 1, name)
