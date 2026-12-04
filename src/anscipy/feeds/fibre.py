"""Detergent fibre analysis and carbohydrate estimation.

Scientific domain: D20 — Feed Chemistry and Evaluation.

These functions calculate operational fibre fractions
from laboratory measurements and estimate composition
by difference.

Method-specific analytical corrections must be applied
before supplying measurements.

Scientific references:
REF-0001, REF-0006, REF-0007, REF-0008, REF-0009.

Detailed methodological review and independent
experimental validation remain pending.
"""

from math import fsum
from numbers import Real

from anscipy.core.constants import PERCENTAGE_FACTOR
from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_percentage,
    validate_positive,
)

_COMPOSITION_TOLERANCE = 1e-12


def _residue_percentage(
    sample_mass: Real,
    corrected_residue_mass: Real,
) -> float:
    """Calculate a gravimetric residue percentage."""
    sample = validate_positive(
        sample_mass,
        "sample_mass",
    )

    residue = validate_non_negative(
        corrected_residue_mass,
        "corrected_residue_mass",
    )

    if residue > sample:
        raise ScientificDomainError(
            "corrected_residue_mass must not exceed sample_mass."
        )

    return (residue / sample) * PERCENTAGE_FACTOR


def neutral_detergent_fibre(
    sample_mass: Real,
    corrected_residue_mass: Real,
) -> float:
    """Calculate neutral detergent fibre percentage.

    Scientific equation: EQ-D20-0019.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass, greater
        than zero.
    corrected_residue_mass : Real
        Net NDF residue mass after applicable
        analytical corrections.

    Returns
    -------
    float
        Neutral detergent fibre percentage on
        the supplied sample mass basis.

    Notes
    -----
    Both masses must use consistent units.

    Container tare and applicable blank corrections
    must already have been accounted for.

    Ash and protein correction conventions depend
    on the selected analytical method.

    This function does not distinguish NDF, aNDF
    and aNDFom automatically.

    References
    ----------
    REF-0001, REF-0006, REF-0008.

    Examples
    --------
    >>> neutral_detergent_fibre(1, 0.4)
    40.0
    >>> neutral_detergent_fibre(2, 1)
    50.0
    """
    return _residue_percentage(
        sample_mass,
        corrected_residue_mass,
    )


def acid_detergent_fibre(
    sample_mass: Real,
    corrected_residue_mass: Real,
) -> float:
    """Calculate acid detergent fibre percentage.

    Scientific equation: EQ-D20-0020.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass.
    corrected_residue_mass : Real
        Net ADF residue mass after applicable
        analytical corrections.

    Returns
    -------
    float
        Acid detergent fibre percentage.

    Notes
    -----
    All masses must use consistent units.

    The function assumes that the selected
    laboratory method has been followed.

    ADF is an operational fibre fraction and
    does not directly measure digestibility.

    References
    ----------
    REF-0001, REF-0006.

    Examples
    --------
    >>> acid_detergent_fibre(1, 0.25)
    25.0
    >>> acid_detergent_fibre(2, 0.5)
    25.0
    """
    return _residue_percentage(
        sample_mass,
        corrected_residue_mass,
    )


def acid_detergent_lignin(
    sample_mass: Real,
    dry_residue_mass: Real,
    ash_mass: Real,
) -> float:
    """Calculate ash-corrected acid detergent lignin.

    Scientific equation: EQ-D20-0021.

    Parameters
    ----------
    sample_mass : Real
        Original analytical sample mass.
    dry_residue_mass : Real
        Net dry lignin residue before ashing.
    ash_mass : Real
        Net residual ash from the same residue.

    Returns
    -------
    float
        Acid detergent lignin percentage.

    Notes
    -----
    Container tare must already be removed.

    All masses must use consistent units.

    Other method-specific corrections must
    be applied where appropriate.

    ADL does not necessarily represent the
    total chemical lignin content.

    References
    ----------
    REF-0001, REF-0006.

    Examples
    --------
    >>> acid_detergent_lignin(1, 0.125, 0.0625)
    6.25
    >>> acid_detergent_lignin(2, 0.5, 0.25)
    12.5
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

    lignin_mass = residue - ash

    return (lignin_mass / sample) * PERCENTAGE_FACTOR


def hemicellulose(
    ndf_percent: Real,
    adf_percent: Real,
) -> float:
    """Estimate hemicellulose by difference.

    Scientific equation: EQ-D20-0022.

    Parameters
    ----------
    ndf_percent : Real
        Neutral detergent fibre percentage.
    adf_percent : Real
        Acid detergent fibre percentage.

    Returns
    -------
    float
        Estimated hemicellulose percentage.

    Notes
    -----
    Both inputs must represent the same sample,
    reporting basis and compatible analytical
    residue corrections.

    This is an indirect estimate rather than
    a direct chemical measurement.

    References
    ----------
    REF-0006, REF-0007.

    Examples
    --------
    >>> hemicellulose(40, 25)
    15.0
    >>> hemicellulose(60, 35)
    25.0
    """
    ndf = validate_percentage(
        ndf_percent,
        "ndf_percent",
    )

    adf = validate_percentage(
        adf_percent,
        "adf_percent",
    )

    if adf > ndf:
        raise ScientificDomainError("adf_percent must not exceed ndf_percent.")

    return ndf - adf


def cellulose(
    adf_percent: Real,
    adl_percent: Real,
) -> float:
    """Estimate cellulose by difference.

    Scientific equation: EQ-D20-0023.

    Parameters
    ----------
    adf_percent : Real
        Acid detergent fibre percentage.
    adl_percent : Real
        Acid detergent lignin percentage.

    Returns
    -------
    float
        Estimated cellulose percentage.

    Notes
    -----
    Both measurements must use the same sample,
    reporting basis and compatible corrections.

    Residual ash and protein may affect the
    estimate.

    References
    ----------
    REF-0006, REF-0007.

    Examples
    --------
    >>> cellulose(25, 5)
    20.0
    >>> cellulose(35, 10)
    25.0
    """
    adf = validate_percentage(
        adf_percent,
        "adf_percent",
    )

    adl = validate_percentage(
        adl_percent,
        "adl_percent",
    )

    if adl > adf:
        raise ScientificDomainError("adl_percent must not exceed adf_percent.")

    return adf - adl


def non_fibre_carbohydrate(
    dry_matter_percent: Real,
    crude_protein_percent: Real,
    ether_extract_percent: Real,
    ash_percent: Real,
    ndf_percent: Real,
    ndicp_percent: Real = 0.0,
) -> float:
    """Estimate non-fibre carbohydrate by difference.

    Scientific equation: EQ-D20-0024.

    Parameters
    ----------
    dry_matter_percent : Real
        Dry matter percentage of the reporting basis.
        Use 100 for a dry matter basis.
    crude_protein_percent : Real
        Crude protein percentage.
    ether_extract_percent : Real
        Ether extract percentage.
    ash_percent : Real
        Total ash percentage.
    ndf_percent : Real
        Neutral detergent fibre percentage,
        excluding residual ash.
    ndicp_percent : Real, optional
        Neutral detergent insoluble crude protein
        percentage on the same reporting basis.
        Defaults to zero.

    Returns
    -------
    float
        Estimated non-fibre carbohydrate percentage.

    Notes
    -----
    All inputs must represent the same sample
    and reporting basis.

    NDICP must not exceed either total crude
    protein or NDF.

    When NDICP is supplied, its protein must
    still be included in the supplied NDF value.

    Do not apply the protein correction twice.

    The default of zero means no additional
    protein correction is applied.

    Small negative remainders within the numerical
    tolerance are corrected to zero.

    Specialised equations for urea-containing
    feeds are outside the current scope.

    This function does not calculate digestible
    non-fibre carbohydrate.

    References
    ----------
    REF-0009.

    Examples
    --------
    >>> non_fibre_carbohydrate(100, 18, 4, 8, 40)
    30.0
    >>> non_fibre_carbohydrate(100, 18, 4, 8, 40, 3)
    33.0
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

    ndf = validate_percentage(
        ndf_percent,
        "ndf_percent",
    )

    ndicp = validate_percentage(
        ndicp_percent,
        "ndicp_percent",
    )

    if max(cp, ee, ash, ndf) > dm:
        raise ScientificDomainError(
            "Individual composition percentages must not exceed dry matter."
        )

    if ndicp > ndf:
        raise ScientificDomainError("ndicp_percent must not exceed ndf_percent.")

    if ndicp > cp:
        raise ScientificDomainError(
            "ndicp_percent must not exceed crude_protein_percent."
        )

    remainder = fsum((dm, -cp, -ee, -ash, -ndf, ndicp))

    if remainder < -_COMPOSITION_TOLERANCE:
        raise ScientificDomainError(
            "The corrected composition must not exceed dry matter."
        )

    return max(0.0, remainder)
