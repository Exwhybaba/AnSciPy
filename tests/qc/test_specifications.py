"""Tests for explicit-rule QC specification assessment."""

import pytest

from anscipy.core.exceptions import ScientificDomainError
from anscipy.qc import ComplianceStatus, assess_specification


def test_no_limits_means_not_assessed():
    result = assess_specification(120, "mg/kg", basis="as_fed")
    assert result.status is ComplianceStatus.NOT_ASSESSED


@pytest.mark.parametrize(
    "value, expected",
    [
        (10, ComplianceStatus.PASS),
        (5, ComplianceStatus.PASS),
        (4.9, ComplianceStatus.FAIL),
    ],
)
def test_simple_acceptance_inclusive_limits(value, expected):
    result = assess_specification(
        value, "percent", basis="dry_matter", minimum=5, maximum=12
    )
    assert result.status is expected


@pytest.mark.parametrize(
    "value, uncertainty, expected",
    [
        (10, 1, ComplianceStatus.PASS),
        (4, 0.5, ComplianceStatus.FAIL),
        (5, 1, ComplianceStatus.INDETERMINATE),
    ],
)
def test_guard_band_rule(value, uncertainty, expected):
    result = assess_specification(
        value,
        "percent",
        basis="dry_matter",
        minimum=5,
        maximum=12,
        uncertainty=uncertainty,
        decision_rule="guard_band",
    )
    assert result.status is expected


def test_guard_band_requires_uncertainty():
    with pytest.raises(ScientificDomainError, match="uncertainty"):
        assess_specification(
            10, "percent", basis="dry_matter", minimum=5, decision_rule="guard_band"
        )


def test_limits_must_be_ordered():
    with pytest.raises(ScientificDomainError, match="minimum"):
        assess_specification(10, "percent", basis="dry_matter", minimum=12, maximum=5)
