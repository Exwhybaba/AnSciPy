"""Calcium calculation from a measured sample digest concentration.

This is a post-measurement mass-balance calculation. It does not implement
digestion, instrument calibration, matrix correction, or a calcium assay.
"""

from numbers import Real

from pint.errors import DimensionalityError, UndefinedUnitError

from anscipy.core.exceptions import ScientificDomainError, UnitError
from anscipy.core.units import Q_
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_positive,
)


def calcium_from_digest(
    measured_concentration: Real,
    concentration_unit: str,
    digest_volume: Real,
    volume_unit: str,
    sample_mass: Real,
    mass_unit: str,
    *,
    dilution_factor: Real = 1,
    blank_concentration: Real = 0,
    reporting_basis: str = "as_fed",
    dry_matter_percent: Real | None = None,
    output_unit: str = "mg/kg",
) -> float:
    """Calculate elemental calcium concentration from a measured digest.

    Equation (mass balance)::

        Ca concentration = (C_sample - C_blank) * V_digest * D / m_sample

    ``C_sample`` and ``C_blank`` are concentrations in the measured digest,
    ``V_digest`` is the total digest volume, ``D`` is any additional dilution
    factor applied before measurement, and ``m_sample`` is the original
    sample mass. The calculation assumes the reported digest concentration
    is elemental calcium and that the stated volume and dilution account for
    the complete sample preparation.

    Parameters
    ----------
    measured_concentration : Real
        Measured calcium concentration in the analyzed solution.
    concentration_unit : str
        Unit for measured and blank concentrations, such as ``"mg/L"``.
    digest_volume : Real
        Final volume representing the complete digest.
    volume_unit : str
        Unit for the digest volume, such as ``"mL"``.
    sample_mass : Real
        Original sample mass before digestion.
    mass_unit : str
        Unit for sample mass, such as ``"g"``.
    dilution_factor : Real, default 1
        Additional dimensionless dilution after the digest was made to volume.
    blank_concentration : Real, default 0
        Calcium-equivalent concentration measured in the analytical blank.
    reporting_basis : {"as_fed", "dry_matter"}, default "as_fed"
        Reporting basis for the original material. Dry matter reporting
        requires ``dry_matter_percent``.
    dry_matter_percent : Real, optional
        Sample dry matter percentage, required for a dry matter result.
    output_unit : str, default "mg/kg"
        Mass-fraction output unit compatible with ``mg/kg`` (for example,
        ``"g/kg"`` or ``"percent"``).

    Returns
    -------
    float
        Elemental calcium mass fraction in ``output_unit``.

    Raises
    ------
    ScientificDomainError
        If concentrations are negative after blank correction, a factor is
        below one, or basis metadata are inconsistent.
    UnitError
        If units are invalid or dimensionally incompatible.

    Notes
    -----
    This calculation is applicable only when the laboratory method measures
    elemental calcium and the aliquot/dilution bookkeeping is represented by
    the supplied values. It does not calculate calcium carbonate content.
    Limestone or feed results must be obtained using a method validated for
    that matrix and purpose. A stoichiometric conversion to CaCO3 would only
    be justified if calcium is known to occur entirely as CaCO3.

    ISO 27085:2009 clause 10.4 has the same concentration-volume/sample-mass
    structure and requires dilution and water-content corrections where
    applicable. That edition is withdrawn, and its scope notes that more
    precise methods are available for products above 5% mineral content.
    This is an arithmetic cross-check only. The function does not reproduce
    its ICP-AES procedure or establish method suitability or compliance. For
    limestone, select a current method validated for that matrix and purpose.

    Examples
    --------
    A measured 20 mg/L calcium digest made to 250 mL from 2.5 g of sample::

        >>> calcium_from_digest(20, "mg/L", 250, "mL", 2.5, "g")
        2000.0

    Convert an as-fed result to dry matter basis for a 90% DM sample::

        >>> result = calcium_from_digest(
        ...     20, "mg/L", 250, "mL", 2.5, "g",
        ...     reporting_basis="dry_matter", dry_matter_percent=90,
        ... )
        >>> round(result, 2)
        2222.22
    """
    measured = validate_non_negative(measured_concentration, "measured_concentration")
    blank = validate_non_negative(blank_concentration, "blank_concentration")
    factor = validate_positive(dilution_factor, "dilution_factor")
    if factor < 1:
        raise ScientificDomainError("dilution_factor must be at least 1.")

    corrected = measured - blank
    if corrected < 0:
        raise ScientificDomainError(
            "blank_concentration must not exceed measured_concentration."
        )

    volume_value = validate_positive(digest_volume, "digest_volume")
    mass_value = validate_positive(sample_mass, "sample_mass")
    for name, unit in (
        ("concentration_unit", concentration_unit),
        ("volume_unit", volume_unit),
        ("mass_unit", mass_unit),
        ("output_unit", output_unit),
    ):
        if not isinstance(unit, str) or not unit.strip():
            raise UnitError(f"{name} must be a non-empty unit string.")

    try:
        digest_mass = (
            Q_(corrected, concentration_unit)
            * Q_(volume_value, volume_unit)
            * factor
            / Q_(mass_value, mass_unit)
        )
        result = digest_mass.to(output_unit)
    except (DimensionalityError, UndefinedUnitError, ValueError, TypeError) as exc:
        raise UnitError("Inputs must produce a mass-fraction output.") from exc

    if reporting_basis == "dry_matter":
        if dry_matter_percent is None:
            raise ScientificDomainError(
                "dry_matter_percent is required for dry matter reporting."
            )
        dm = validate_numeric(dry_matter_percent, "dry_matter_percent")
        if not 0 < dm <= 100:
            raise ScientificDomainError(
                "dry_matter_percent must be greater than 0 and at most 100."
            )
        result *= 100 / dm
    elif reporting_basis == "as_fed":
        if dry_matter_percent is not None:
            raise ScientificDomainError(
                "dry_matter_percent is only used for dry matter reporting."
            )
    else:
        raise ScientificDomainError("reporting_basis must be 'as_fed' or 'dry_matter'.")

    return validate_numeric(result.magnitude, "calcium_concentration")


__all__ = ["calcium_from_digest"]
