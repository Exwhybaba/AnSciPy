"""Scientific measurement and concentration conversions."""

from numbers import Real

from pint.errors import (
    DimensionalityError,
    OffsetUnitCalculusError,
    UndefinedUnitError,
)

from anscipy.core.constants import (
    PARTS_PER_MILLION_FACTOR,
    PERCENTAGE_FACTOR,
)
from anscipy.core.exceptions import UnitError
from anscipy.core.units import Q_
from anscipy.core.validation import (
    validate_numeric,
    validate_percentage,
    validate_proportion,
    validate_range,
)


def convert_units(
    value: Real,
    from_unit: str,
    to_unit: str,
) -> float:
    """Convert a finite scalar between compatible physical units.

    Parameters
    ----------
    value : Real
        Numerical magnitude in the original unit.
    from_unit : str
        Original measurement unit.
    to_unit : str
        Desired measurement unit.

    Returns
    -------
    float
        Converted numerical magnitude.

    Raises
    ------
    ValidationError
        If the numerical input or result is invalid.
    UnitError
        If units are undefined or incompatible.
    """
    magnitude = validate_numeric(value)

    if not isinstance(from_unit, str) or not from_unit.strip():
        raise UnitError("from_unit must be a non-empty string.")

    if not isinstance(to_unit, str) or not to_unit.strip():
        raise UnitError("to_unit must be a non-empty string.")

    try:
        quantity = Q_(magnitude, from_unit)
        result = quantity.to(to_unit)

    except (
        DimensionalityError,
        UndefinedUnitError,
        OffsetUnitCalculusError,
        ValueError,
        TypeError,
        SyntaxError,
        AssertionError,
    ) as exc:
        raise UnitError(f"Cannot convert from '{from_unit}' to '{to_unit}'.") from exc

    return validate_numeric(result.magnitude, "converted value")


def percentage_to_proportion(value: Real) -> float:
    """Convert a bounded percentage to a proportion."""
    percentage = validate_percentage(value)

    return percentage / PERCENTAGE_FACTOR


def proportion_to_percentage(value: Real) -> float:
    """Convert a proportion to a bounded percentage."""
    proportion = validate_proportion(value)

    return proportion * PERCENTAGE_FACTOR


def proportion_to_ppm(value: Real) -> float:
    """Convert a proportion to parts per million."""
    proportion = validate_proportion(value)

    return proportion * PARTS_PER_MILLION_FACTOR


def ppm_to_proportion(value: Real) -> float:
    """Convert bounded parts per million to a proportion."""
    ppm = validate_range(
        value,
        0,
        PARTS_PER_MILLION_FACTOR,
        "ppm",
    )

    return ppm / PARTS_PER_MILLION_FACTOR


def percentage_to_ppm(value: Real) -> float:
    """Convert a bounded percentage to parts per million."""
    proportion = percentage_to_proportion(value)

    return proportion_to_ppm(proportion)


def ppm_to_percentage(value: Real) -> float:
    """Convert bounded parts per million to a percentage."""
    proportion = ppm_to_proportion(value)

    return proportion_to_percentage(proportion)
