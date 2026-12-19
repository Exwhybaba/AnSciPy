"""Calculation and repeatability checks for ISO 6490-1 calcium titration.

These utilities calculate elemental calcium from measured titration inputs.
They do not perform the wet-chemistry procedure or establish method fitness
for a particular sample matrix.
"""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from numbers import Real

from anscipy.core.exceptions import ScientificDomainError
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_positive,
)


@dataclass(frozen=True, slots=True)
class CalciumDuplicateResult:
    """Result of the ISO 6490-1 duplicate repeatability check.

    ``reported_calcium_g_per_kg`` is ``None`` when the pair fails the
    repeatability criterion. The mean is retained for review in either case.
    """

    first_result_g_per_kg: float
    second_result_g_per_kg: float
    mean_g_per_kg: float
    difference_g_per_kg: float
    repeatability_limit_g_per_kg: float
    repeatability_passed: bool
    reported_calcium_g_per_kg: int | None


def iso_6490_calcium_g_per_kg(
    titre_volume_ml: Real,
    permanganate_equivalent_concentration_mol_per_l: Real,
    sample_mass_g: Real,
    aliquot_volume_ml: Real,
) -> float:
    """Calculate elemental calcium concentration from one ISO 6490-1 titration.

    Implements the clause 8.1 mass-balance equation, in g/kg::

        Ca = 20.04 * V * c / m * (250 / V')

    ``c`` is the exact *equivalent concentration* ``c(1/5 KMnO4)`` in
    mol/L, as defined for the standard solution in ISO 6490-1 clause 4.9.
    It is five times the molecular molarity of KMnO4. Do not pass molecular
    KMnO4 molarity into this parameter.

    The fixed 250 mL term is the test-solution volume specified in clause
    7.3.2. ``V'`` is the aliquot drawn from that solution. The function
    accepts nonnegative titre volume (zero returns zero) and requires positive
    concentration, sample mass and aliquot volume. It checks that the aliquot
    does not exceed the 250 mL test solution, but does not determine whether
    the aliquot contains the 10–40 mg calcium called for by clause 7.3.3.

    This is a calculation from measured inputs only. It does not perform
    sampling, ashing, digestion, precipitation, filtration, titration or
    method selection. The supplied PDF copy used for the source review bears
    an iTeh preview watermark; its provenance has not been authenticated.

    Parameters
    ----------
    titre_volume_ml : Real
        Standard volumetric potassium permanganate volume, in millilitres.
    permanganate_equivalent_concentration_mol_per_l : Real
        Exact ``c(1/5 KMnO4)`` concentration, in moles per litre.
    sample_mass_g : Real
        Test portion mass, in grams.
    aliquot_volume_ml : Real
        Aliquot taken from the 250 mL test solution, in millilitres.

    Returns
    -------
    float
        Elemental calcium content, in grams per kilogram of sample.

    Raises
    ------
    ScientificDomainError
        If any required positive quantity is not positive, titre is negative,
        or aliquot volume exceeds the 250 mL test-solution volume.
    ValidationError
        If an input is not a finite real number.

    Examples
    --------
    >>> iso_6490_calcium_g_per_kg(10, 0.1, 5, 25)
    40.08
    >>> iso_6490_calcium_g_per_kg(7.99, 0.1, 1, 10)
    400.299
    """
    titre = validate_non_negative(titre_volume_ml, "titre_volume_ml")
    concentration = validate_positive(
        permanganate_equivalent_concentration_mol_per_l,
        "permanganate_equivalent_concentration_mol_per_l",
    )
    mass = validate_positive(sample_mass_g, "sample_mass_g")
    aliquot = validate_positive(aliquot_volume_ml, "aliquot_volume_ml")
    if aliquot > 250:
        raise ScientificDomainError("aliquot_volume_ml must not exceed 250 mL.")

    result = 20.04 * titre * concentration / mass * (250.0 / aliquot)
    return validate_numeric(result, "calcium_g_per_kg")


def evaluate_iso_6490_duplicates(
    first_result_g_per_kg: Real,
    second_result_g_per_kg: Real,
) -> CalciumDuplicateResult:
    """Check two ISO 6490-1 results and report their mean when acceptable.

    Clause 7.4 calls for two determinations from the same test sample.
    Clause 8.2 allows a difference of at most 1 g/kg below a mean of 50 g/kg,
    and at most 2% of the mean at or above 50 g/kg. Clause 8.1 reports the
    arithmetic mean to the nearest 1 g/kg when the repeatability rule passes.

    This function checks only the numeric criterion. It cannot establish that
    the determinations were performed by the same analyst simultaneously or
    in rapid succession, nor that the samples followed the complete method.

    A failed pair returns ``repeatability_passed=False`` and
    ``reported_calcium_g_per_kg=None``; the unrounded mean remains available
    for investigation.

    Examples
    --------
    >>> result = evaluate_iso_6490_duplicates(40.0, 40.8)
    >>> (result.repeatability_passed, result.reported_calcium_g_per_kg)
    (True, 40)
    >>> evaluate_iso_6490_duplicates(40, 42).reported_calcium_g_per_kg is None
    True
    """
    first = validate_non_negative(first_result_g_per_kg, "first_result_g_per_kg")
    second = validate_non_negative(second_result_g_per_kg, "second_result_g_per_kg")
    mean = (first + second) / 2.0
    difference = abs(first - second)
    limit = 1.0 if mean < 50.0 else 0.02 * mean
    passed = difference <= limit
    reported = (
        int(Decimal(str(mean)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        if passed
        else None
    )
    return CalciumDuplicateResult(
        first_result_g_per_kg=first,
        second_result_g_per_kg=second,
        mean_g_per_kg=mean,
        difference_g_per_kg=difference,
        repeatability_limit_g_per_kg=limit,
        repeatability_passed=passed,
        reported_calcium_g_per_kg=reported,
    )


__all__ = [
    "CalciumDuplicateResult",
    "evaluate_iso_6490_duplicates",
    "iso_6490_calcium_g_per_kg",
]
