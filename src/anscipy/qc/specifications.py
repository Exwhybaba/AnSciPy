"""Explicit-rule assessment of measured values against specifications."""

from dataclasses import dataclass
from enum import StrEnum

from pint.errors import DimensionalityError, UndefinedUnitError

from anscipy.core.exceptions import ScientificDomainError, UnitError
from anscipy.core.units import Q_
from anscipy.core.validation import validate_non_negative, validate_numeric


class ComplianceStatus(StrEnum):
    """Possible outcomes of specification assessment."""

    PASS = "PASS"
    FAIL = "FAIL"
    INDETERMINATE = "INDETERMINATE"
    NOT_ASSESSED = "NOT_ASSESSED"


@dataclass(frozen=True, slots=True)
class SpecificationAssessment:
    """Structured result with the supplied limit and decision-rule context."""

    value: float
    unit: str
    status: ComplianceStatus
    decision_rule: str
    minimum: float | None
    maximum: float | None
    uncertainty: float | None
    basis: str


def assess_specification(
    value: float,
    unit: str,
    *,
    basis: str,
    minimum: float | None = None,
    maximum: float | None = None,
    uncertainty: float | None = None,
    decision_rule: str = "simple_acceptance",
) -> SpecificationAssessment:
    """Assess a value against supplied limits using an explicit decision rule.

    Limits and uncertainty are expressed in ``unit``. If both limits are
    omitted, the result is ``NOT_ASSESSED``. The ``simple_acceptance`` rule
    compares the point result with inclusive limits. The ``guard_band`` rule
    requires an expanded uncertainty magnitude and returns ``PASS`` only
    when the full interval is within specification, ``FAIL`` when the
    interval does not overlap the specification, and ``INDETERMINATE`` when
    the interval crosses a limit.

    This utility does not define suitable limits, uncertainty estimates, or
    rules for any particular analyte, material, analytical method, or
    jurisdiction. The caller must supply the applicable basis and rule.
    """
    result = validate_numeric(value, "value")
    if not isinstance(unit, str) or not unit.strip():
        raise UnitError("unit must be a non-empty unit string.")
    if not isinstance(basis, str) or not basis.strip():
        raise ScientificDomainError("basis must be specified.")
    if decision_rule not in {"simple_acceptance", "guard_band"}:
        raise ScientificDomainError(
            "decision_rule must be 'simple_acceptance' or 'guard_band'."
        )

    try:
        Q_(1, unit).to(unit)
    except (DimensionalityError, UndefinedUnitError, ValueError, TypeError) as exc:
        raise UnitError(f"Invalid specification unit '{unit}'.") from exc

    low = None if minimum is None else validate_numeric(minimum, "minimum")
    high = None if maximum is None else validate_numeric(maximum, "maximum")
    unc = (
        None
        if uncertainty is None
        else validate_non_negative(uncertainty, "uncertainty")
    )
    if low is None and high is None:
        return SpecificationAssessment(
            result,
            unit,
            ComplianceStatus.NOT_ASSESSED,
            decision_rule,
            None,
            None,
            unc,
            basis,
        )
    if low is not None and high is not None and low > high:
        raise ScientificDomainError("minimum must not exceed maximum.")
    if decision_rule == "guard_band" and unc is None:
        raise ScientificDomainError(
            "uncertainty is required for the guard_band decision rule."
        )
    if decision_rule == "simple_acceptance" and unc is not None:
        raise ScientificDomainError(
            "uncertainty requires the guard_band decision rule."
        )

    if decision_rule == "simple_acceptance":
        passed = (low is None or result >= low) and (high is None or result <= high)
        status = ComplianceStatus.PASS if passed else ComplianceStatus.FAIL
    else:
        assert unc is not None
        interval_low = result - unc
        interval_high = result + unc
        wholly_inside = (low is None or interval_low >= low) and (
            high is None or interval_high <= high
        )
        wholly_outside = (high is not None and interval_low > high) or (
            low is not None and interval_high < low
        )
        if wholly_inside:
            status = ComplianceStatus.PASS
        elif wholly_outside:
            status = ComplianceStatus.FAIL
        else:
            status = ComplianceStatus.INDETERMINATE

    return SpecificationAssessment(
        result, unit, status, decision_rule, low, high, unc, basis
    )


__all__ = [
    "ComplianceStatus",
    "SpecificationAssessment",
    "assess_specification",
]
