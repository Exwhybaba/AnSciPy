"""Scientific calculations for feed proximate analysis.

This module provides mathematical calculations based on
measurements obtained through appropriate laboratory methods.

References
----------
FAO. 2011. Quality Assurance for Animal Feed Analysis
Laboratories. FAO Animal Production and Health Manual No. 14.

https://www.fao.org/4/i2441e/i2441e00.pdf

Scientific reference identifier: REF-0001.
"""

from numbers import Real

from anscipy.core.constants import PERCENTAGE_FACTOR
from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
    validate_positive,
)


def dry_matter(
    original_mass: Real,
    dry_mass: Real,
) -> float:
    """Calculate the dry matter percentage of a sample.

    Scientific equation: EQ-D20-0001.

    Parameters
    ----------
    original_mass : Real
        Net sample mass before drying. Must be positive.
    dry_mass : Real
        Net sample mass after drying. Must be non-negative.

    Returns
    -------
    float
        Dry matter percentage on the original sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the sample masses are scientifically invalid.

    Notes
    -----
    Both masses must use the same measurement unit.

    The calculation assumes an appropriate drying method
    has been applied to the sample.

    Examples
    --------
    >>> dry_matter(100, 88)
    88.0
    """
    original = validate_positive(
        original_mass,
        "original_mass",
    )

    dried = validate_non_negative(
        dry_mass,
        "dry_mass",
    )

    if dried > original:
        raise ScientificDomainError("dry_mass must not exceed original_mass.")

    return (dried / original) * PERCENTAGE_FACTOR


def moisture_content(
    dry_matter_percent: Real,
) -> float:
    """Calculate apparent moisture from dry matter percentage.

    Scientific equation: EQ-D20-0002.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage between zero and 100.

    Returns
    -------
    float
        Apparent moisture percentage on the original basis.

    Notes
    -----
    Loss during drying may include volatile substances
    other than water.

    Examples
    --------
    >>> moisture_content(88)
    12.0
    """
    dm = validate_percentage(
        dry_matter_percent,
        "dry_matter_percent",
    )

    return PERCENTAGE_FACTOR - dm


def dry_matter_from_dish(
    dish_mass: Real,
    dish_original_mass: Real,
    dish_dry_mass: Real,
) -> float:
    """Calculate dry matter from laboratory dish measurements.

    Scientific equation: EQ-D20-0003.

    Parameters
    ----------
    dish_mass : Real
        Mass of the empty laboratory dish.
    dish_original_mass : Real
        Combined mass of the dish and original sample.
    dish_dry_mass : Real
        Combined mass of the dish and dried sample.

    Returns
    -------
    float
        Dry matter percentage on the original sample basis.

    Notes
    -----
    All measurements must use the same mass unit and
    the same laboratory dish assembly.

    Examples
    --------
    >>> round(dry_matter_from_dish(30, 35, 34.4), 2)
    88.0
    """
    dish = validate_positive(
        dish_mass,
        "dish_mass",
    )

    original = validate_positive(
        dish_original_mass,
        "dish_original_mass",
    )

    dried = validate_non_negative(
        dish_dry_mass,
        "dish_dry_mass",
    )

    if original <= dish:
        raise ScientificDomainError("dish_original_mass must exceed dish_mass.")

    if dried < dish:
        raise ScientificDomainError("dish_dry_mass must not be less than dish_mass.")

    if dried > original:
        raise ScientificDomainError("dish_dry_mass must not exceed dish_original_mass.")

    original_sample = original - dish
    dry_sample = dried - dish

    return dry_matter(
        original_sample,
        dry_sample,
    )


def crude_protein(
    nitrogen_percent: Real,
    conversion_factor: Real = 6.25,
) -> float:
    """Estimate crude protein from measured nitrogen content.

    Scientific equation: EQ-D20-0004.
    Scientific reference: REF-0001.

    Parameters
    ----------
    nitrogen_percent : Real
        Measured nitrogen concentration expressed as a
        percentage between zero and 100.
    conversion_factor : Real, optional
        Nitrogen-to-protein conversion factor.
        Must be finite and strictly positive.
        Defaults to 6.25 for conventional feed analysis.

    Returns
    -------
    float
        Estimated crude protein percentage on the same
        measurement basis as the nitrogen input.

    Raises
    ------
    ValidationError
        If an input or calculated result is not finite.
    ScientificDomainError
        If nitrogen is outside its valid range or the
        conversion factor is not positive.

    Notes
    -----
    Crude protein is calculated as nitrogen percentage
    multiplied by the conversion factor.

    The conventional factor of 6.25 assumes an average
    protein nitrogen concentration of 16 percent.

    Non-protein nitrogen contributes to the calculated
    crude protein equivalent. Therefore, the result may
    exceed 100 percent for some nitrogen-rich materials.

    This function does not measure true protein, amino
    acid composition, digestibility or protein quality.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, pages 92 and 94.

    Examples
    --------
    >>> crude_protein(3.2)
    20.0

    >>> crude_protein(2, conversion_factor=5.70)
    11.4

    >>> crude_protein(46.6)
    291.25
    """
    nitrogen = validate_percentage(
        nitrogen_percent,
        "nitrogen_percent",
    )

    factor = validate_positive(
        conversion_factor,
        "conversion_factor",
    )

    result = nitrogen * factor

    return validate_numeric(result, "crude_protein")
