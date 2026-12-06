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

from math import fsum
from numbers import Real

from anscipy.core.constants import PERCENTAGE_FACTOR
from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
    validate_positive,
)

_COMPOSITION_TOLERANCE = 1e-12


def dry_matter(
    original_mass: Real,
    dry_mass: Real,
) -> float:
    """Calculate the dry matter percentage of a sample.

    Scientific equation: EQ-D20-0001.
    Scientific reference: REF-0001.
    Scientific review: SV-D20-0001.

    Parameters
    ----------
    original_mass : Real
        Net sample mass before drying. Must be positive.
    dry_mass : Real
        Net sample mass after drying. Must be non-negative
        and must not exceed the original sample mass.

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
    Dry matter is calculated as the ratio of the dried
    sample mass to the original sample mass, multiplied
    by 100.

    Both masses must use the same measurement unit and
    represent the same sample.

    The equation is mathematically derived from the
    gravimetric laboratory dish calculation described
    in FAO (2011), printed page 84, Section 7.

    The calculation assumes that an appropriate drying
    procedure has been applied to the sample. Different
    feed materials may require different drying conditions.

    Volatile substances lost during drying may influence
    the measured dry matter content.

    The function returns a floating-point result without
    imposing laboratory reporting precision. The referenced
    analytical procedure reports results to one decimal place.

    Sample preparation, drying completeness, measurement
    uncertainty and laboratory quality control are not
    evaluated by this function.

    Original-source mathematical agreement has been
    documented. Independent experimental validation
    remains outstanding.

    References
    ----------
    .. [1] FAO. 2011. Quality assurance for animal feed
       analysis laboratories. FAO Animal Production and
       Health Manual No. 14. Rome. Printed pages 83-85.
       https://www.fao.org/4/i2441e/i2441e00.pdf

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
    Scientific reference: REF-0001.
    Scientific review: SV-D20-0001.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage between zero and 100,
        expressed on the original sample basis.

    Returns
    -------
    float
        Apparent moisture percentage on the original basis.

    Raises
    ------
    ValidationError
        If the input is not a finite real number.
    ScientificDomainError
        If the dry matter percentage is outside the
        permitted range.

    Notes
    -----
    Apparent moisture is calculated by subtracting the
    dry matter percentage from 100.

    The equation corresponds directly to the calculation
    described in FAO (2011), printed page 85, Section 7.

    Loss during drying may include volatile substances
    other than water. Consequently, apparent moisture
    determined by loss on drying does not necessarily
    represent the true water content of the sample.

    The scientific interpretation depends on the drying
    procedure used to obtain the dry matter percentage.

    The function returns a floating-point result without
    imposing laboratory reporting precision. The referenced
    analytical procedure reports results to one decimal place.

    Measurement uncertainty and analytical method suitability
    are not evaluated by this function.

    Original-source mathematical agreement has been
    documented. Independent experimental validation
    remains outstanding.

    References
    ----------
    .. [1] FAO. 2011. Quality assurance for animal feed
       analysis laboratories. FAO Animal Production and
       Health Manual No. 14. Rome. Printed pages 83-85.
       https://www.fao.org/4/i2441e/i2441e00.pdf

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
    Scientific reference: REF-0001.
    Scientific review: SV-D20-0001.

    Parameters
    ----------
    dish_mass : Real
        Mass of the empty laboratory dish. Must be positive.
    dish_original_mass : Real
        Combined mass of the dish and original sample.
        Must exceed the empty dish mass.
    dish_dry_mass : Real
        Combined mass of the dish and dried sample.
        Must not be less than the empty dish mass or
        exceed the combined original mass.

    Returns
    -------
    float
        Dry matter percentage on the original sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the laboratory dish measurements are
        scientifically invalid.

    Notes
    -----
    The empty dish mass is subtracted from the combined
    original and dried sample masses to obtain the
    corresponding net sample masses.

    The equation corresponds directly to the gravimetric
    calculation described in FAO (2011), printed page 84,
    Section 7.

    The published measurement symbols correspond to:

    W1: dish_mass.
    W2: dish_original_mass.
    W3: dish_dry_mass.

    All measurements must use the same mass unit and
    the same laboratory dish assembly.

    The calculation assumes that the dish mass remains
    unchanged and that an appropriate drying procedure
    has been applied to the sample.

    The referenced general procedure uses oven drying
    at 103 degrees Celsius, with a tolerance of 2 degrees
    Celsius. Alternative drying procedures are required
    for certain feed materials.

    The function does not verify drying temperature,
    drying duration, constant mass, sample preparation
    or laboratory quality control.

    Subtracting nearly equal dish measurements may
    amplify the effects of measurement uncertainty
    and floating-point rounding.

    The function returns a floating-point result without
    imposing laboratory reporting precision. The referenced
    analytical procedure reports results to one decimal place.

    Original-source mathematical agreement has been
    documented. Independent experimental validation
    remains outstanding.

    References
    ----------
    .. [1] FAO. 2011. Quality assurance for animal feed
       analysis laboratories. FAO Animal Production and
       Health Manual No. 14. Rome. Printed pages 83-85.
       https://www.fao.org/4/i2441e/i2441e00.pdf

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
    Scientific source review: SV-D20-0002.

    Parameters
    ----------
    nitrogen_percent : Real
        Measured nitrogen concentration expressed as a
        mass percentage between zero and 100.
    conversion_factor : Real, optional
        Dimensionless nitrogen-to-protein conversion factor.
        Must be finite and strictly positive.
        Defaults to 6.25 for conventional feed analysis.

    Returns
    -------
    float
        Estimated crude protein equivalent percentage on
        the same measurement basis as the nitrogen input.

    Raises
    ------
    ValidationError
        If an input or calculated result is not finite,
        or an input is not a supported real number.
    ScientificDomainError
        If nitrogen is outside its valid range or the
        conversion factor is not positive.

    Notes
    -----
    Crude protein is calculated as nitrogen percentage
    multiplied by the conversion factor.

    The equation is documented in both the Kjeldahl and
    combustion calculation sections of FAO (2011).

    The conventional factor of 6.25 assumes an average
    protein nitrogen concentration of 16 percent.

    FAO (2011) identifies conversion factors of 6.25 for
    conventional feeds and forages, 5.70 for wheat grains,
    and 6.38 for milk and milk products.

    The appropriate factor depends on the material and
    analytical convention. This function does not select
    the conversion factor automatically.

    Nitrogen measurements obtained using Kjeldahl and
    combustion methods may differ. This function accepts
    measured nitrogen and does not perform laboratory
    nitrogen determination.

    Non-protein nitrogen contributes to the calculated
    crude protein equivalent. Therefore, the result may
    exceed 100 percent for some nitrogen-rich materials.

    This function does not measure true protein, amino
    acid composition, digestibility or protein quality.

    The calculation retains floating-point precision.
    Laboratory reporting precision should follow the
    applicable analytical method and reporting requirements.

    Original-source equation verification does not establish
    independent experimental accuracy or expert approval.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. FAO Animal Production and Health Manual
    No. 14, Rome.

    Kjeldahl method: printed pages 90-93, calculation
    on page 92, Section 7.

    Combustion method: printed pages 93-95, calculation
    on page 94, Section 7.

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


def ash_content(
    sample_mass: Real,
    ash_mass: Real,
) -> float:
    """Calculate crude ash from net sample and residue masses.

    Scientific equation: EQ-D20-0005.
    Scientific reference: REF-0001.

    Parameters
    ----------
    sample_mass : Real
        Original sample mass. Must be strictly positive.
    ash_mass : Real
        Residue mass following appropriate incineration.
        Must be non-negative and not exceed sample mass.

    Returns
    -------
    float
        Crude ash percentage on the original sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the supplied masses violate physical constraints.

    Notes
    -----
    Both masses must use the same measurement unit.

    Crude ash is an operational analytical measurement,
    not a determination of individual mineral concentrations.

    The referenced laboratory method excludes mineral
    mixtures.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 86.

    Examples
    --------
    >>> round(ash_content(5, 0.35), 2)
    7.0

    >>> ash_content(100, 8)
    8.0
    """
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    ash = validate_non_negative(
        ash_mass,
        "ash_mass",
    )

    if ash > sample:
        raise ScientificDomainError("ash_mass must not exceed sample_mass.")

    return (ash / sample) * 100.0


def ash_content_from_crucible(
    crucible_mass: Real,
    crucible_sample_mass: Real,
    crucible_ash_mass: Real,
) -> float:
    """Calculate crude ash from laboratory crucible masses.

    Scientific equation: EQ-D20-0006.
    Scientific reference: REF-0001.

    Parameters
    ----------
    crucible_mass : Real
        Mass of the empty crucible.
    crucible_sample_mass : Real
        Combined mass of crucible and original sample.
    crucible_ash_mass : Real
        Combined mass of crucible and ash residue.

    Returns
    -------
    float
        Crude ash percentage on the original sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the crucible measurements are inconsistent.

    Notes
    -----
    All measurements must use the same mass unit.
    The same crucible must be used throughout.

    This function performs the gravimetric calculation
    but does not verify laboratory method suitability.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 86.

    Examples
    --------
    >>> round(ash_content_from_crucible(25, 30, 25.35), 2)
    7.0
    """
    crucible = validate_positive(
        crucible_mass,
        "crucible_mass",
    )

    sample = validate_positive(
        crucible_sample_mass,
        "crucible_sample_mass",
    )

    ash = validate_non_negative(
        crucible_ash_mass,
        "crucible_ash_mass",
    )

    if sample <= crucible:
        raise ScientificDomainError("crucible_sample_mass must exceed crucible_mass.")

    if ash < crucible:
        raise ScientificDomainError(
            "crucible_ash_mass must not be below crucible_mass."
        )

    if ash > sample:
        raise ScientificDomainError(
            "crucible_ash_mass must not exceed crucible_sample_mass."
        )

    net_sample_mass = sample - crucible
    net_ash_mass = ash - crucible

    return ash_content(
        net_sample_mass,
        net_ash_mass,
    )


def organic_matter(
    dry_matter_percent: Real,
    ash_percent: Real,
) -> float:
    """Calculate organic matter from dry matter and ash.

    Scientific equation: EQ-D20-0007.
    Scientific reference: REF-0001.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage between zero and 100.
        Use 100 for calculations on a dry matter basis.
    ash_percent : Real
        Ash percentage on the same measurement basis
        as the supplied dry matter percentage.

    Returns
    -------
    float
        Organic matter percentage on the input basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If percentages are outside their valid range
        or ash exceeds dry matter.

    Notes
    -----
    Both percentages must use the same measurement basis.

    Organic matter is calculated by difference and does
    not represent digestible organic matter.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 81.

    Examples
    --------
    >>> organic_matter(90, 7)
    83.0

    >>> organic_matter(100, 8)
    92.0
    """
    dm = validate_percentage(
        dry_matter_percent,
        "dry_matter_percent",
    )

    ash = validate_percentage(
        ash_percent,
        "ash_percent",
    )

    if ash > dm:
        raise ScientificDomainError("ash_percent must not exceed dry_matter_percent.")

    return dm - ash


def ether_extract(
    sample_mass: Real,
    extract_mass: Real,
) -> float:
    """Calculate crude fat from recovered solvent extract.

    Scientific equation: EQ-D20-0008.
    Scientific reference: REF-0001.

    Parameters
    ----------
    sample_mass : Real
        Original sample mass. Must be strictly positive.
    extract_mass : Real
        Recovered extract mass. Must be non-negative
        and must not exceed the sample mass.

    Returns
    -------
    float
        Ether extract percentage on the sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the masses violate the calculation constraints.

    Notes
    -----
    Both masses must use the same measurement unit.

    Ether extract may include solvent-soluble compounds
    other than lipids. Laboratory method suitability
    and extraction completeness are not verified.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 97.

    Examples
    --------
    >>> ether_extract(5, 0.25)
    5.0
    """
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    extract = validate_non_negative(
        extract_mass,
        "extract_mass",
    )

    if extract > sample:
        raise ScientificDomainError("extract_mass must not exceed sample_mass.")

    return (extract / sample) * PERCENTAGE_FACTOR


def ether_extract_from_flask(
    sample_mass: Real,
    flask_mass: Real,
    flask_extract_mass: Real,
) -> float:
    """Calculate ether extract from laboratory flask masses.

    Scientific equation: EQ-D20-0009.
    Scientific reference: REF-0001.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass.
    flask_mass : Real
        Tare mass of the flask assembly.
    flask_extract_mass : Real
        Combined mass of the flask assembly and
        recovered extract.

    Returns
    -------
    float
        Ether extract percentage on the sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the measurements are inconsistent.

    Notes
    -----
    All masses must use the same measurement unit.
    The flask assembly must remain unchanged.

    Residual solvent must have been appropriately
    removed before weighing. Blank correction is
    not performed by this function.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 97.

    Examples
    --------
    >>> ether_extract_from_flask(5, 50, 50.25)
    5.0
    """
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    flask = validate_positive(
        flask_mass,
        "flask_mass",
    )

    combined = validate_positive(
        flask_extract_mass,
        "flask_extract_mass",
    )

    if combined < flask:
        raise ScientificDomainError("flask_extract_mass must not be below flask_mass.")

    extract_mass = combined - flask

    return ether_extract(sample, extract_mass)


def crude_fibre(
    sample_mass: Real,
    dry_residue_mass: Real,
    ash_mass: Real,
) -> float:
    """Calculate crude fibre from ash-corrected residue.

    Scientific equation: EQ-D20-0010.
    Scientific reference: REF-0001.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass.
    dry_residue_mass : Real
        Net dried residue following appropriate digestion.
    ash_mass : Real
        Net ash remaining after incineration of the
        dried fibre residue.

    Returns
    -------
    float
        Crude fibre percentage on the sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the masses violate calculation constraints.

    Notes
    -----
    All masses must use the same measurement unit.

    Crude fibre is an operational analytical fraction
    and is not equivalent to total dietary fibre,
    neutral detergent fibre or acid detergent fibre.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 100.

    Examples
    --------
    >>> round(crude_fibre(5, 0.85, 0.15), 2)
    14.0
    """
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    residue = validate_non_negative(
        dry_residue_mass,
        "dry_residue_mass",
    )

    ash = validate_non_negative(
        ash_mass,
        "ash_mass",
    )

    if residue > sample:
        raise ScientificDomainError("dry_residue_mass must not exceed sample_mass.")

    if ash > residue:
        raise ScientificDomainError("ash_mass must not exceed dry_residue_mass.")

    fibre_mass = residue - ash

    return (fibre_mass / sample) * PERCENTAGE_FACTOR


def crude_fibre_from_crucible(
    sample_mass: Real,
    crucible_dry_residue_mass: Real,
    crucible_ash_mass: Real,
) -> float:
    """Calculate crude fibre from laboratory crucible masses.

    Scientific equation: EQ-D20-0011.
    Scientific reference: REF-0001.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass.
    crucible_dry_residue_mass : Real
        Combined mass of crucible and dried residue.
    crucible_ash_mass : Real
        Combined mass of crucible and ash remaining
        after incineration.

    Returns
    -------
    float
        Crude fibre percentage on the sample basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If the measurements are inconsistent.

    Notes
    -----
    All masses must use the same measurement unit.
    Crucible tare must remain unchanged.

    The crucible tare cancels when the combined ash
    mass is subtracted from the combined dry residue
    mass. Individual net residue masses cannot be
    validated without additional measurements.

    References
    ----------
    FAO (2011). Quality Assurance for Animal Feed Analysis
    Laboratories. Manual No. 14, page 100.

    Examples
    --------
    >>> round(crude_fibre_from_crucible(5, 25.85, 25.15), 2)
    14.0
    """
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    residue = validate_positive(
        crucible_dry_residue_mass,
        "crucible_dry_residue_mass",
    )

    ash = validate_positive(
        crucible_ash_mass,
        "crucible_ash_mass",
    )

    if ash > residue:
        raise ScientificDomainError(
            "crucible_ash_mass must not exceed crucible_dry_residue_mass."
        )

    fibre_mass = residue - ash

    if fibre_mass > sample:
        raise ScientificDomainError(
            "Calculated fibre mass must not exceed sample_mass."
        )

    return (fibre_mass / sample) * PERCENTAGE_FACTOR


def _composition_difference(
    dry_matter_percent: float,
    *components: float,
) -> float:
    """Calculate a non-negative composition remainder.

    Inputs must already have been validated.

    Negligible negative differences caused by floating-point
    arithmetic are corrected to zero. Larger negative
    differences indicate an inconsistent composition.
    """
    remainder = fsum((dry_matter_percent, *(-value for value in components)))

    if remainder < -_COMPOSITION_TOLERANCE:
        raise ScientificDomainError(
            "The sum of the supplied components must not exceed dry matter."
        )

    return max(0.0, remainder)


def nitrogen_free_extract(
    dry_matter_percent: Real,
    crude_protein_percent: Real,
    ether_extract_percent: Real,
    crude_fibre_percent: Real,
    ash_percent: Real,
) -> float:
    """Estimate nitrogen-free extract by difference.

    Scientific equation: EQ-D20-0012.
    Scientific references: REF-0002, REF-0003.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage of the sample.
        Use 100 for dry matter basis calculations.
    crude_protein_percent : Real
        Crude protein percentage.
    ether_extract_percent : Real
        Ether extract percentage.
    crude_fibre_percent : Real
        Crude fibre percentage.
    ash_percent : Real
        Crude ash percentage.

    Returns
    -------
    float
        Nitrogen-free extract percentage on the
        supplied reporting basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If an input is outside the valid percentage
        range or the component sum exceeds dry matter.

    Notes
    -----
    All measurements must describe the same feed
    material and use the same reporting basis.

    Nitrogen-free extract is an operational estimate
    by difference, not a direct measurement of
    carbohydrate content or digestibility.

    Errors in the individual analytical measurements
    contribute to the calculated result.

    Crude protein equivalents above 100 percent are
    not supported by this composition calculation.

    References
    ----------
    FAO. Nutrition of Fish and Crustaceans:
    A Laboratory Manual, section 3.6.

    Cherian, G. A Guide to the Principles of Animal
    Nutrition. Introduction to Nutrition.

    Examples
    --------
    >>> nitrogen_free_extract(90, 20, 5, 14, 7)
    44.0
    >>> nitrogen_free_extract(100, 20, 5, 14, 7)
    54.0
    """
    dm = validate_percentage(
        dry_matter_percent,
        "dry_matter_percent",
    )

    cp = validate_percentage(
        crude_protein_percent,
        "crude_protein_percent",
    )

    ee = validate_percentage(
        ether_extract_percent,
        "ether_extract_percent",
    )

    cf = validate_percentage(
        crude_fibre_percent,
        "crude_fibre_percent",
    )

    ash = validate_percentage(
        ash_percent,
        "ash_percent",
    )

    return _composition_difference(
        dm,
        cp,
        ee,
        cf,
        ash,
    )


def total_carbohydrate(
    dry_matter_percent: Real,
    crude_protein_percent: Real,
    ether_extract_percent: Real,
    ash_percent: Real,
) -> float:
    """Estimate total carbohydrate by difference.

    Scientific equation: EQ-D20-0013.
    Scientific references: REF-0002, REF-0003.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage of the sample.
        Use 100 for dry matter basis calculations.
    crude_protein_percent : Real
        Crude protein percentage.
    ether_extract_percent : Real
        Ether extract percentage.
    ash_percent : Real
        Crude ash percentage.

    Returns
    -------
    float
        Estimated total carbohydrate percentage
        on the supplied reporting basis.

    Raises
    ------
    ValidationError
        If an input is not a finite real number.
    ScientificDomainError
        If an input is outside the valid percentage
        range or the component sum exceeds dry matter.

    Notes
    -----
    All measurements must describe the same feed
    material and use the same reporting basis.

    Under conventional proximate analysis, this
    estimate equals crude fibre plus nitrogen-free
    extract for a consistent composition.

    The result may include non-carbohydrate organic
    compounds and does not quantify individual
    carbohydrates or their digestibility.

    Crude protein equivalents above 100 percent are
    not supported by this composition calculation.

    References
    ----------
    FAO. Nutrition of Fish and Crustaceans:
    A Laboratory Manual, section 3.6.

    Cherian, G. A Guide to the Principles of Animal
    Nutrition. Introduction to Nutrition.

    Examples
    --------
    >>> total_carbohydrate(90, 20, 5, 7)
    58.0
    >>> total_carbohydrate(100, 20, 5, 7)
    68.0
    """
    dm = validate_percentage(
        dry_matter_percent,
        "dry_matter_percent",
    )

    cp = validate_percentage(
        crude_protein_percent,
        "crude_protein_percent",
    )

    ee = validate_percentage(
        ether_extract_percent,
        "ether_extract_percent",
    )

    ash = validate_percentage(
        ash_percent,
        "ash_percent",
    )

    return _composition_difference(
        dm,
        cp,
        ee,
        ash,
    )
