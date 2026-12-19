"""Calcimeter calculation of feed carbonates as calcium carbonate equivalent."""

from numbers import Real

from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_positive,
)


def carbonate_equivalent_from_calcimeter(
    sample_co2_ml: Real,
    reference_co2_ml: Real,
    sample_mass_g: Real,
) -> float:
    """Calculate carbonate content as CaCO3 equivalent, in percent by mass.

    Implements the calculation in Part P, section 6 of Commission
    Implementing Regulation (EU) 2025/782::

        X = V * 100 / (V1 * 2 * m)

    ``V`` is CO2 released by the sample portion (mL), ``V1`` is CO2 released
    by 0.5 g pure CaCO3 under the same conditions (mL), and ``m`` is sample
    mass (g). Use measured volumes from the prescribed calcimeter procedure;
    this function does not perform the assay or apply temperature/pressure
    corrections.

    This reports total carbonates conventionally as CaCO3 equivalent. It is
    not elemental calcium concentration and does not establish CaCO3 purity
    when other carbonates are present. Part P excludes feed containing iron
    carbonate and requires sample and control runs under the same conditions.

    Parameters
    ----------
    sample_co2_ml : Real
        CO2 volume released by the sample portion, in millilitres.
    reference_co2_ml : Real
        CO2 volume released by 0.5 g pure CaCO3 control, in millilitres.
    sample_mass_g : Real
        Sample portion mass, in grams.

    Returns
    -------
    float
        Carbonate content expressed as CaCO3 equivalent, percent by mass.

    Raises
    ------
    ScientificDomainError
        If the sample CO2 volume is negative or reference volume/sample mass
        is not positive.

    Examples
    --------
    A 1 g portion releasing 80 mL when the 0.5 g control releases 100 mL::

        >>> carbonate_equivalent_from_calcimeter(80, 100, 1)
        40.0
    """
    sample_volume = validate_non_negative(sample_co2_ml, "sample_co2_ml")
    reference_volume = validate_positive(reference_co2_ml, "reference_co2_ml")
    mass = validate_positive(sample_mass_g, "sample_mass_g")

    result = sample_volume * 100.0 / (reference_volume * 2.0 * mass)
    return validate_numeric(result, "carbonate_equivalent")


__all__ = ["carbonate_equivalent_from_calcimeter"]
