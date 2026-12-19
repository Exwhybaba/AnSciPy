"""Post-measurement calculations for the ISO 14902 soya-product assay.

These functions do not perform extraction, enzyme incubation, colorimetry,
centrifugation, or method selection.
"""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation, localcontext
from math import isclose
from numbers import Real

from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
    validate_positive,
)


@dataclass(frozen=True, slots=True)
class TrypsinActivityCheck:
    """Result of checking the trypsin working-solution absorbance response."""

    absorbance_difference: float
    lower_limit: float
    upper_limit: float
    passed: bool


def trypsin_inhibition_percent(
    standard_absorbance: Real,
    standard_blank_absorbance: Real,
    sample_absorbance: Real,
    sample_blank_absorbance: Real,
) -> float:
    """Calculate the inhibition percentage for a diluted soya extract.

    Implements the absorbance correction in ISO 14902:2001, 10.1::

        i = ((Ar - Abr) - (As - Abs)) / (Ar - Abr) * 100

    ``Ar`` and ``Abr`` are the standard and its blank; ``As`` and ``Abs`` are
    the sample and its blank. Absorbances are measured at 410 nm as specified
    by the method. The function returns the raw calculated percentage and does
    not clamp values to 0–100; out-of-range results can arise from measurement
    variation and require laboratory interpretation.

    This is an intermediate assay calculation, not trypsin inhibitor activity
    in mg/g. The latter calculation is omitted because the supplied text
    extraction loses the fraction and exponent formatting in clause 10.2.

    Examples
    --------
    >>> trypsin_inhibition_percent(0.40, 0.02, 0.21, 0.02)
    50.0
    """
    ar = validate_non_negative(standard_absorbance, "standard_absorbance")
    abr = validate_non_negative(standard_blank_absorbance, "standard_blank_absorbance")
    sample = validate_non_negative(sample_absorbance, "sample_absorbance")
    sample_blank = validate_non_negative(
        sample_blank_absorbance, "sample_blank_absorbance"
    )
    standard_net = ar - abr
    if standard_net <= 0:
        raise ScientificDomainError(
            "Blank-corrected standard absorbance must be positive."
        )

    return ((standard_net - (sample - sample_blank)) / standard_net) * 100.0


def check_trypsin_working_solution(
    working_solution_absorbance: Real,
    blank_absorbance: Real,
) -> TrypsinActivityCheck:
    """Check working-solution response against ISO 14902:2001, 9.4.

    The method specifies a blank-corrected absorbance difference of
    0.380 ± 0.050 for each trypsin batch. This reports whether the measured
    difference is within the inclusive 0.330–0.430 interval; it does not
    diagnose the cause of a failure or establish overall assay validity.

    Examples
    --------
    >>> check_trypsin_working_solution(0.40, 0.02).passed
    True
    >>> check_trypsin_working_solution(0.50, 0.02).passed
    False
    """
    working = validate_non_negative(
        working_solution_absorbance, "working_solution_absorbance"
    )
    blank = validate_non_negative(blank_absorbance, "blank_absorbance")
    difference = working - blank
    lower, upper = 0.330, 0.430

    return TrypsinActivityCheck(
        absorbance_difference=difference,
        lower_limit=lower,
        upper_limit=upper,
        passed=(
            (
                difference > lower
                or isclose(difference, lower, rel_tol=0.0, abs_tol=1e-12)
            )
            and (
                difference < upper
                or isclose(difference, upper, rel_tol=0.0, abs_tol=1e-12)
            )
        ),
    )


def trypsin_inhibitor_activity_mg_per_g(
    inhibition_percent: Real,
    trypsin_mass_mg: Real,
    sample_extract_volume_ml: Real,
    sample_mass_g: Real,
) -> float:
    """Calculate trypsin inhibitor activity using ISO 14902:2001, 10.2.

    ``sample_extract_volume_ml`` is V, the volume selected from Annex A's
    dilution scheme. The method's dilution term is ``f1 = 10000 / V`` and its
    conversion factor is ``f2 = 2.8e-4``. The reported result is rounded to
    the nearest 0.1 mg/g using half-up rounding.

    This calculator does not perform the assay, choose a dilution from an
    expected TIA, apply the method's detection limit, or validate a sample
    matrix. ISO 14902 specifies the method for soya products.

    Examples
    --------
    >>> trypsin_inhibitor_activity_mg_per_g(50, 27, 76, 1)
    0.5
    >>> trypsin_inhibitor_activity_mg_per_g(50, 27, 38, 1)
    1.0
    """
    inhibition = validate_percentage(inhibition_percent, "inhibition_percent")
    trypsin_mass = validate_positive(trypsin_mass_mg, "trypsin_mass_mg")
    extract_volume = validate_positive(
        sample_extract_volume_ml, "sample_extract_volume_ml"
    )
    sample_mass = validate_positive(sample_mass_g, "sample_mass_g")

    try:
        with localcontext() as context:
            context.prec = 50
            inhibition_d = Decimal(str(inhibition))
            trypsin_mass_d = Decimal(str(trypsin_mass))
            extract_volume_d = Decimal(str(extract_volume))
            sample_mass_d = Decimal(str(sample_mass))
            f1 = Decimal("10000") / extract_volume_d
            unrounded = (
                inhibition_d
                * trypsin_mass_d
                * f1
                * Decimal("2.8e-4")
                / (Decimal("100") * sample_mass_d)
            )
            result = float(unrounded.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
    except (InvalidOperation, OverflowError) as exc:
        raise ScientificDomainError(
            "Calculated trypsin inhibitor activity cannot be represented."
        ) from exc

    return validate_numeric(result, "trypsin_inhibitor_activity_mg_per_g")


__all__ = [
    "TrypsinActivityCheck",
    "check_trypsin_working_solution",
    "trypsin_inhibition_percent",
    "trypsin_inhibitor_activity_mg_per_g",
]
