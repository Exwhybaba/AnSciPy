"""Feed nutrient concentration and mass basis conversions.

These functions assume that the measured constituent
is conserved when the water content changes.

Scientific domain: D20.
Scientific references: REF-0004, REF-0005.

Numerical limitations
---------------------
Calculations use double-precision floating-point arithmetic.
Extreme input magnitudes may cause intermediate overflow or
underflow. Non-finite conversion results are rejected.
The implementation is intended for practical scientific
measurements rather than arbitrary-precision arithmetic.
"""

from numbers import Real

from anscipy.core.constants import PERCENTAGE_FACTOR
from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
)


def _validate_positive_dry_matter(
    value: Real,
    name: str,
) -> float:
    """Validate dry matter used as a denominator."""
    dm = validate_percentage(value, name)

    if dm == 0:
        raise ScientificDomainError(f"{name} must be greater than zero.")

    return dm


def convert_nutrient_basis(
    concentration: Real,
    source_dry_matter_percent: Real,
    target_dry_matter_percent: Real,
) -> float:
    """Convert a concentration between moisture bases.

    Scientific equation: EQ-D20-0016.

    Parameters
    ----------
    concentration : Real
        Non-negative concentration per unit feed mass.
    source_dry_matter_percent : Real
        Source dry matter percentage, greater than
        zero and no greater than 100.
    target_dry_matter_percent : Real
        Target dry matter percentage from 0 to 100.

    Returns
    -------
    float
        Converted concentration in the original
        concentration unit.

    Raises
    ------
    ValidationError
        If an input or result is not finite.
    ScientificDomainError
        If an input is outside its valid domain.

    Notes
    -----
    The constituent is assumed to be conserved.
    Only water content changes.

    Concentrations may represent percentages,
    g/kg, mg/kg, kcal/kg or other quantities
    expressed per unit feed mass.

    This function is not suitable for converting
    moisture concentration itself.

    References
    ----------
    REF-0004: Penn State University Extension,
    How's Your Forage Quality This Year?

    REF-0005: Penn State University Extension,
    Determining Forage Dry Matter.

    Examples
    --------
    >>> convert_nutrient_basis(20, 80, 100)
    25.0
    >>> convert_nutrient_basis(25, 100, 80)
    20.0
    """
    value = validate_non_negative(
        concentration,
        "concentration",
    )

    source = _validate_positive_dry_matter(
        source_dry_matter_percent,
        "source_dry_matter_percent",
    )

    target = validate_percentage(
        target_dry_matter_percent,
        "target_dry_matter_percent",
    )

    if target == 0 or value == 0:
        return 0.0

    result = value * (target / source)

    return validate_numeric(
        result,
        "converted_concentration",
    )


def as_fed_to_dry_matter(
    concentration: Real,
    dry_matter_percent: Real,
) -> float:
    """Convert an as-fed concentration to dry matter basis.

    Scientific equation: EQ-D20-0014.

    Parameters
    ----------
    concentration : Real
        Non-negative as-fed concentration.
    dry_matter_percent : Real
        Feed dry matter percentage, greater than
        zero and no greater than 100.

    Returns
    -------
    float
        Dry matter concentration in the original unit.

    Notes
    -----
    The measured constituent must be conserved.
    Concentrations are not universally limited to 100.

    References
    ----------
    REF-0004, REF-0005.

    Examples
    --------
    >>> as_fed_to_dry_matter(20, 80)
    25.0
    >>> as_fed_to_dry_matter(2400, 80)
    3000.0
    """
    return convert_nutrient_basis(
        concentration,
        dry_matter_percent,
        PERCENTAGE_FACTOR,
    )


def dry_matter_to_as_fed(
    concentration: Real,
    dry_matter_percent: Real,
) -> float:
    """Convert a dry matter concentration to as-fed basis.

    Scientific equation: EQ-D20-0015.

    Parameters
    ----------
    concentration : Real
        Non-negative dry matter concentration.
    dry_matter_percent : Real
        Target dry matter percentage from 0 to 100.

    Returns
    -------
    float
        As-fed concentration in the original unit.

    Notes
    -----
    Only water content is assumed to change.
    Zero target dry matter is a mathematical boundary.

    References
    ----------
    REF-0004, REF-0005.

    Examples
    --------
    >>> dry_matter_to_as_fed(25, 80)
    20.0
    >>> dry_matter_to_as_fed(3000, 80)
    2400.0
    """
    return convert_nutrient_basis(
        concentration,
        PERCENTAGE_FACTOR,
        dry_matter_percent,
    )


def dry_matter_mass(
    feed_mass: Real,
    dry_matter_percent: Real,
) -> float:
    """Calculate dry matter mass from total feed mass.

    Scientific equation: EQ-D20-0017.

    Parameters
    ----------
    feed_mass : Real
        Non-negative as-fed mass.
    dry_matter_percent : Real
        Feed dry matter percentage from 0 to 100.

    Returns
    -------
    float
        Dry matter mass in the original mass unit.

    References
    ----------
    REF-0005.

    Examples
    --------
    >>> dry_matter_mass(100, 70)
    70.0
    >>> dry_matter_mass(50, 80)
    40.0
    """
    mass = validate_non_negative(
        feed_mass,
        "feed_mass",
    )

    dm = validate_percentage(
        dry_matter_percent,
        "dry_matter_percent",
    )

    return mass * (dm / PERCENTAGE_FACTOR)


def as_fed_mass(
    dry_mass: Real,
    dry_matter_percent: Real,
) -> float:
    """Calculate as-fed mass from dry matter mass.

    Scientific equation: EQ-D20-0018.

    Parameters
    ----------
    dry_mass : Real
        Non-negative dry matter mass.
    dry_matter_percent : Real
        Target dry matter percentage, greater than
        zero and no greater than 100.

    Returns
    -------
    float
        As-fed mass in the original mass unit.

    Raises
    ------
    ScientificDomainError
        If dry matter percentage is zero or outside
        the valid percentage range.
    ValidationError
        If an input or result is not finite.

    References
    ----------
    REF-0005.

    Examples
    --------
    >>> as_fed_mass(70, 70)
    100.0
    >>> as_fed_mass(40, 80)
    50.0
    """
    mass = validate_non_negative(
        dry_mass,
        "dry_mass",
    )

    dm = _validate_positive_dry_matter(
        dry_matter_percent,
        "dry_matter_percent",
    )

    if mass == 0:
        return 0.0

    result = mass * (PERCENTAGE_FACTOR / dm)

    return validate_numeric(
        result,
        "as_fed_mass",
    )
