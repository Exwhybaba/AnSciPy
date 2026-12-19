"""Post-measurement calculation for total phosphorus in a feed digest.

This module calculates from a concentration obtained through a validated
photometric calibration. It does not perform digestion, colour development,
spectrophotometry, or method selection.
"""

from dataclasses import dataclass
from decimal import Decimal
from numbers import Real

from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_positive,
)


def total_phosphorus_percent_from_digest(
    calibrated_concentration_ug_per_ml: Real,
    sample_mass_g: Real,
    *,
    digest_volume_ml: Real = 500,
    dilution_factor: Real = 1,
) -> float:
    """Calculate total elemental phosphorus as percent of the sample.

    The concentration is the phosphorus concentration read from the method's
    calibration curve for the diluted sample solution, before adding colour
    reagent. The EU photometric method uses a 500 mL sample solution and
    dilutes an aliquot as needed. ``dilution_factor`` is the ratio of the
    diluted aliquot volume to the original filtrate aliquot volume.

    Mass balance (with concentration in µg/mL, volume in mL, and sample mass
    in g)::

        P (%) = concentration * dilution_factor * digest_volume
                / (10_000 * sample_mass)

    The factor 10,000 converts micrograms per gram to percent by mass. No
    phosphorus-to-P2O5 conversion is made. Negative calibration results are
    rejected rather than silently reported as zero.

    This calculation matches the routine 500 mL digest pathway described in
    Annex III, Part N of Commission Implementing Regulation (EU) 2024/771.
    Special preparation for mucilage-rich materials is outside this function.
    The method is intended especially for low-phosphorus feeds; the regulation
    advises that a gravimetric method may be used for phosphorus-rich products.

    Parameters
    ----------
    calibrated_concentration_ug_per_ml : Real
        Elemental phosphorus concentration from the calibration curve, in
        micrograms per millilitre of diluted sample solution.
    sample_mass_g : Real
        Original sample mass represented by the digest, in grams.
    digest_volume_ml : Real, default 500
        Final solution volume representing the sample, in millilitres.
    dilution_factor : Real, default 1
        Subsequent aliquot dilution ratio; must be at least one.

    Returns
    -------
    float
        Total elemental phosphorus as percent by mass of the original sample.

    Raises
    ------
    ScientificDomainError
        If an input is negative, a dilution factor is below one, or the
        calculated phosphorus content exceeds 100 percent.

    Examples
    --------
    >>> total_phosphorus_percent_from_digest(20, 1, dilution_factor=10)
    10.0
    >>> total_phosphorus_percent_from_digest(20, 5, dilution_factor=1)
    0.2
    """
    concentration = validate_non_negative(
        calibrated_concentration_ug_per_ml, "calibrated_concentration_ug_per_ml"
    )
    mass = validate_positive(sample_mass_g, "sample_mass_g")
    volume = validate_positive(digest_volume_ml, "digest_volume_ml")
    dilution = validate_positive(dilution_factor, "dilution_factor")
    if dilution < 1:
        raise ScientificDomainError("dilution_factor must be at least 1.")

    result = concentration * dilution * volume / (10_000.0 * mass)
    result = validate_numeric(result, "total_phosphorus_percent")
    if result > 100:
        raise ScientificDomainError(
            "calculated phosphorus content exceeds 100%; review the inputs."
        )
    return result


@dataclass(frozen=True, slots=True)
class PhosphorusDuplicateResult:
    """Numerical outcome of the EU photometric method repeatability rule."""

    first_result_percent: float
    second_result_percent: float
    mean_percent: float
    difference_percentage_points: float
    limit: float
    limit_unit: str
    repeatability_passed: bool
    reported_mean_percent: float | None


def evaluate_total_phosphorus_duplicates(
    first_result_percent: Real,
    second_result_percent: Real,
) -> PhosphorusDuplicateResult:
    """Assess a pair against the method's total-phosphorus repeatability rule.

    The rule allows a difference no greater than 3% relative to the higher
    result when the pair mean is below 5% P, and no greater than 0.15
    percentage points when the mean is at least 5% P. Using the arithmetic
    mean to select the threshold is an explicit software convention for pairs
    straddling 5%; confirm the laboratory's reporting interpretation.

    Passing this numeric comparison does not establish that the laboratory
    followed the analytical method or meets any accreditation requirement.

    Examples
    --------
    >>> evaluate_total_phosphorus_duplicates(1.00, 1.02).repeatability_passed
    True
    >>> evaluate_total_phosphorus_duplicates(5.00, 5.16).repeatability_passed
    False
    """
    first = validate_non_negative(first_result_percent, "first_result_percent")
    second = validate_non_negative(second_result_percent, "second_result_percent")
    first_decimal = Decimal(str(first))
    second_decimal = Decimal(str(second))
    mean_decimal = (first_decimal + second_decimal) / 2
    difference_decimal = abs(first_decimal - second_decimal)
    mean = float(mean_decimal)
    difference = float(difference_decimal)
    if mean_decimal < Decimal("5"):
        limit_decimal = Decimal("0.03") * max(first_decimal, second_decimal)
        unit = "relative_fraction_of_higher_result"
    else:
        limit_decimal = Decimal("0.15")
        unit = "percentage_points"
    limit = float(limit_decimal)
    # Decimal comparison keeps exact method boundary cases from failing due
    # only to binary floating-point representation.
    passed = difference_decimal <= limit_decimal
    return PhosphorusDuplicateResult(
        first_result_percent=first,
        second_result_percent=second,
        mean_percent=mean,
        difference_percentage_points=difference,
        limit=limit,
        limit_unit=unit,
        repeatability_passed=passed,
        reported_mean_percent=mean if passed else None,
    )


__all__ = [
    "PhosphorusDuplicateResult",
    "evaluate_total_phosphorus_duplicates",
    "total_phosphorus_percent_from_digest",
]
