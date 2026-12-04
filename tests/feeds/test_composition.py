"""Tests for integrated proximate composition analysis."""

import json
from dataclasses import FrozenInstanceError
from math import fsum

import pytest

from anscipy.core.exceptions import (
    ScientificDomainError,
    ValidationError,
)
from anscipy.feeds import (
    ProximateComposition,
    proximate_analysis,
)

ABS_TOLERANCE = 1.0e-10

MEASURED_FIELDS = (
    "dry_matter_percent",
    "crude_protein_percent",
    "ether_extract_percent",
    "crude_fibre_percent",
    "ash_percent",
)

DERIVED_FIELDS = (
    "moisture_percent",
    "organic_matter_percent",
    "nitrogen_free_extract_percent",
    "total_carbohydrate_percent",
    "composition_total_percent",
)

METADATA_FIELDS = (
    "basis",
    "original_dry_matter_percent",
)

VALID_INPUTS = {
    "dry_matter_percent": 90.0,
    "crude_protein_percent": 18.0,
    "ether_extract_percent": 4.0,
    "crude_fibre_percent": 7.0,
    "ash_percent": 6.0,
}

INVALID_TYPES = (
    True,
    False,
    None,
    "10",
    [],
    {},
    1 + 2j,
)

NON_FINITE_VALUES = (
    float("nan"),
    float("inf"),
    float("-inf"),
)


@pytest.fixture
def standard_feed():
    """Return a standard synthetic feed composition."""
    return proximate_analysis(**VALID_INPUTS)


# ============================================================
# 1. Object construction
# ============================================================


def test_proximate_analysis_return_type(standard_feed):
    """The public function returns a composition object."""
    assert isinstance(standard_feed, ProximateComposition)


def test_direct_construction(standard_feed):
    """Direct construction and the public function agree."""
    direct = ProximateComposition(90, 18, 4, 7, 6)

    assert direct == standard_feed


@pytest.mark.parametrize("field", MEASURED_FIELDS)
def test_measured_fields(standard_feed, field):
    """Measured composition values are preserved."""
    assert getattr(standard_feed, field) == VALID_INPUTS[field]


@pytest.mark.parametrize("field", MEASURED_FIELDS)
def test_measured_fields_are_floats(field):
    """Integer inputs are converted to floating-point values."""
    feed = ProximateComposition(90, 18, 4, 7, 6)

    assert type(getattr(feed, field)) is float


def test_default_reporting_basis(standard_feed):
    """The default reporting basis is as-fed."""
    assert standard_feed.basis == "as_fed"


def test_original_dry_matter_metadata(standard_feed):
    """Original dry matter is automatically preserved."""
    assert standard_feed.original_dry_matter_percent == 90.0


def test_explicit_original_dry_matter():
    """Matching original dry matter is accepted."""
    feed = ProximateComposition(
        90,
        18,
        4,
        7,
        6,
        original_dry_matter_percent=90,
    )

    assert feed.original_dry_matter_percent == 90.0


# ============================================================
# 2. Derived scientific properties
# ============================================================


@pytest.mark.parametrize(
    "field, expected",
    [
        ("moisture_percent", 10.0),
        ("organic_matter_percent", 84.0),
        ("nitrogen_free_extract_percent", 55.0),
        ("total_carbohydrate_percent", 62.0),
        ("composition_total_percent", 100.0),
    ],
)
def test_derived_properties(standard_feed, field, expected):
    """Derived scientific values match analytical expectations."""
    assert getattr(standard_feed, field) == pytest.approx(
        expected,
        abs=ABS_TOLERANCE,
        rel=0,
    )


# ============================================================
# 3. Invalid input types
# ============================================================


@pytest.mark.parametrize(
    "constructor",
    [ProximateComposition, proximate_analysis],
)
@pytest.mark.parametrize("field", MEASURED_FIELDS)
@pytest.mark.parametrize("invalid_value", INVALID_TYPES)
def test_invalid_input_types(
    constructor,
    field,
    invalid_value,
):
    """Reject non-numerical and Boolean composition values."""
    inputs = VALID_INPUTS.copy()
    inputs[field] = invalid_value

    with pytest.raises(ValidationError):
        constructor(**inputs)


# ============================================================
# 4. Non-finite numerical values
# ============================================================


@pytest.mark.parametrize(
    "constructor",
    [ProximateComposition, proximate_analysis],
)
@pytest.mark.parametrize("field", MEASURED_FIELDS)
@pytest.mark.parametrize("invalid_value", NON_FINITE_VALUES)
def test_non_finite_values(
    constructor,
    field,
    invalid_value,
):
    """Reject NaN and positive or negative infinity."""
    inputs = VALID_INPUTS.copy()
    inputs[field] = invalid_value

    with pytest.raises(ValidationError):
        constructor(**inputs)


# ============================================================
# 5. Invalid percentages
# ============================================================


@pytest.mark.parametrize(
    "constructor",
    [ProximateComposition, proximate_analysis],
)
@pytest.mark.parametrize("field", MEASURED_FIELDS)
@pytest.mark.parametrize(
    "invalid_value",
    [-0.01, -1.0, 100.01, 101.0],
)
def test_invalid_percentage_range(
    constructor,
    field,
    invalid_value,
):
    """Composition percentages must lie between zero and 100."""
    inputs = VALID_INPUTS.copy()
    inputs[field] = invalid_value

    with pytest.raises(ScientificDomainError):
        constructor(**inputs)


# ============================================================
# 6. Scientific composition constraints
# ============================================================


@pytest.mark.parametrize("field", MEASURED_FIELDS[1:])
def test_individual_component_exceeds_dry_matter(field):
    """No individual constituent may exceed available DM."""
    inputs = {
        "dry_matter_percent": 20.0,
        "crude_protein_percent": 0.0,
        "ether_extract_percent": 0.0,
        "crude_fibre_percent": 0.0,
        "ash_percent": 0.0,
    }

    inputs[field] = 21.0

    with pytest.raises(
        ScientificDomainError,
        match="Individual composition percentages",
    ):
        proximate_analysis(**inputs)


@pytest.mark.parametrize(
    "values",
    [
        (80, 40, 20, 15, 10),
        (90, 40, 20, 20, 20),
        (100, 50, 30, 20, 10),
        (25, 10, 10, 5, 5),
        (1, 0.5, 0.5, 0.5, 0),
    ],
)
def test_component_sum_exceeds_dry_matter(values):
    """Reject compositions exceeding available dry matter."""
    with pytest.raises(
        ScientificDomainError,
        match="sum of proximate components",
    ):
        proximate_analysis(*values)


@pytest.mark.parametrize("field", MEASURED_FIELDS[1:])
def test_zero_dry_matter_with_nonzero_component(field):
    """A zero-DM sample cannot contain dry constituents."""
    inputs = dict.fromkeys(MEASURED_FIELDS, 0.0)
    inputs[field] = 0.01

    with pytest.raises(ScientificDomainError):
        proximate_analysis(**inputs)


# ============================================================
# 7. Mathematical boundaries
# ============================================================


def test_zero_dry_matter():
    """A zero-DM mathematical sample contains 100% moisture."""
    feed = proximate_analysis(0, 0, 0, 0, 0)

    assert feed.moisture_percent == 100.0
    assert feed.organic_matter_percent == 0.0
    assert feed.nitrogen_free_extract_percent == 0.0
    assert feed.total_carbohydrate_percent == 0.0
    assert feed.composition_total_percent == 100.0


def test_complete_dry_matter():
    """A completely dry sample contains no apparent moisture."""
    feed = proximate_analysis(100, 20, 5, 10, 8)

    assert feed.moisture_percent == 0.0
    assert feed.organic_matter_percent == 92.0
    assert feed.nitrogen_free_extract_percent == 57.0


def test_complete_component_balance():
    """NFE is zero when measured constituents exhaust DM."""
    feed = proximate_analysis(80, 30, 10, 25, 15)

    assert feed.nitrogen_free_extract_percent == 0.0
    assert feed.total_carbohydrate_percent == 25.0


@pytest.mark.parametrize("field", MEASURED_FIELDS[1:])
def test_single_component_mathematical_boundary(field):
    """A single constituent may exhaust the mathematical DM."""
    inputs = dict.fromkeys(MEASURED_FIELDS, 0.0)
    inputs["dry_matter_percent"] = 100.0
    inputs[field] = 100.0

    feed = proximate_analysis(**inputs)

    assert feed.nitrogen_free_extract_percent == 0.0
    assert feed.composition_total_percent == 100.0


def test_all_dry_matter_assigned_to_nfe():
    """Unassigned DM is allocated to NFE by difference."""
    feed = proximate_analysis(100, 0, 0, 0, 0)

    assert feed.nitrogen_free_extract_percent == 100.0
    assert feed.total_carbohydrate_percent == 100.0


# ============================================================
# 8. Reporting basis metadata
# ============================================================


@pytest.mark.parametrize(
    "invalid_basis",
    [
        "wet",
        "DM",
        "AS_FED",
        "",
        None,
        True,
        1,
        [],
        {},
    ],
)
def test_invalid_reporting_basis(invalid_basis):
    """Reject unsupported reporting basis metadata."""
    with pytest.raises(ValidationError, match="basis must be"):
        ProximateComposition(
            90,
            18,
            4,
            7,
            6,
            basis=invalid_basis,
        )


def test_inconsistent_as_fed_metadata():
    """Original and current DM must agree on an as-fed basis."""
    with pytest.raises(
        ScientificDomainError,
        match="Original dry matter must equal",
    ):
        ProximateComposition(
            90,
            18,
            4,
            7,
            6,
            original_dry_matter_percent=80,
        )


def test_direct_dry_matter_basis_construction():
    """Direct DM-basis construction preserves sample metadata."""
    feed = ProximateComposition(
        100,
        20,
        5,
        10,
        8,
        basis="dry_matter",
        original_dry_matter_percent=90,
    )

    assert feed.basis == "dry_matter"
    assert feed.dry_matter_percent == 100.0
    assert feed.original_dry_matter_percent == 90.0
    assert feed.moisture_percent == 0.0


def test_dry_matter_basis_requires_100_percent_dm():
    """Dry matter reporting basis requires exactly 100% DM."""
    with pytest.raises(
        ScientificDomainError,
        match="Dry matter basis requires",
    ):
        ProximateComposition(
            90,
            18,
            4,
            7,
            6,
            basis="dry_matter",
            original_dry_matter_percent=90,
        )


def test_missing_original_dry_matter():
    """Direct DM-basis construction requires original DM."""
    with pytest.raises(
        ValidationError,
        match="Original dry matter is required",
    ):
        ProximateComposition(
            100,
            20,
            5,
            10,
            8,
            basis="dry_matter",
        )


def test_zero_original_dry_matter():
    """A zero-DM sample cannot have a dry matter basis."""
    with pytest.raises(
        ScientificDomainError,
        match="Dry matter basis is undefined",
    ):
        ProximateComposition(
            100,
            20,
            5,
            10,
            8,
            basis="dry_matter",
            original_dry_matter_percent=0,
        )


@pytest.mark.parametrize(
    "basis, dm",
    [
        ("as_fed", 90),
        ("dry_matter", 100),
    ],
)
@pytest.mark.parametrize(
    "invalid_original_dm",
    [
        True,
        False,
        "90",
        [],
        {},
        float("nan"),
        float("inf"),
        float("-inf"),
        -1,
        101,
    ],
)
def test_invalid_original_dry_matter(
    basis,
    dm,
    invalid_original_dm,
):
    """Original dry matter metadata must be scientifically valid."""
    with pytest.raises(ValidationError):
        ProximateComposition(
            dm,
            18,
            4,
            7,
            6,
            basis=basis,
            original_dry_matter_percent=invalid_original_dm,
        )


# ============================================================
# 9. Immutability
# ============================================================


@pytest.mark.parametrize(
    "field",
    MEASURED_FIELDS + METADATA_FIELDS,
)
def test_composition_immutability(standard_feed, field):
    """Validated fields cannot be modified normally."""
    with pytest.raises(FrozenInstanceError):
        setattr(standard_feed, field, 50)


@pytest.mark.parametrize("field", DERIVED_FIELDS)
def test_derived_properties_are_read_only(
    standard_feed,
    field,
):
    """Calculated properties cannot be overwritten."""
    with pytest.raises((AttributeError, TypeError, FrozenInstanceError)):
        setattr(standard_feed, field, 50)


def test_composition_has_no_instance_dictionary(standard_feed):
    """Slots prevent an ordinary instance dictionary."""
    assert not hasattr(standard_feed, "__dict__")


# ============================================================
# 10. Dictionary export
# ============================================================


def test_dictionary_export_type(standard_feed):
    """Composition export returns a standard dictionary."""
    assert isinstance(standard_feed.to_dict(), dict)


def test_dictionary_export_fields(standard_feed):
    """All documented fields are included in the export."""
    expected_fields = set(MEASURED_FIELDS + DERIVED_FIELDS + METADATA_FIELDS)

    assert set(standard_feed.to_dict()) == expected_fields


@pytest.mark.parametrize(
    "field",
    MEASURED_FIELDS + DERIVED_FIELDS + METADATA_FIELDS,
)
def test_dictionary_export_values(standard_feed, field):
    """Exported values agree with the composition object."""
    assert standard_feed.to_dict()[field] == getattr(
        standard_feed,
        field,
    )


def test_dictionary_export_independence(standard_feed):
    """Changing an exported dictionary does not alter the object."""
    exported = standard_feed.to_dict()
    exported["crude_protein_percent"] = 99.0

    assert standard_feed.crude_protein_percent == 18.0


def test_json_serialisation(standard_feed):
    """Composition export supports standard JSON serialisation."""
    exported = standard_feed.to_dict()

    encoded = json.dumps(exported, allow_nan=False)
    decoded = json.loads(encoded)

    assert decoded == exported


# ============================================================
# 11. Dry matter basis conversion
# ============================================================


@pytest.mark.parametrize(
    "field, expected",
    [
        ("dry_matter_percent", 100.0),
        ("moisture_percent", 0.0),
        ("crude_protein_percent", 20.0),
        ("ether_extract_percent", 40 / 9),
        ("crude_fibre_percent", 70 / 9),
        ("ash_percent", 60 / 9),
        ("nitrogen_free_extract_percent", 550 / 9),
        ("organic_matter_percent", 840 / 9),
        ("total_carbohydrate_percent", 620 / 9),
        ("composition_total_percent", 100.0),
    ],
)
def test_dry_matter_basis_conversion(
    standard_feed,
    field,
    expected,
):
    """DM-basis conversion matches analytical calculations."""
    converted = standard_feed.to_dry_matter_basis()

    assert getattr(converted, field) == pytest.approx(
        expected,
        abs=ABS_TOLERANCE,
        rel=0,
    )


def test_dry_matter_conversion_metadata(standard_feed):
    """Basis conversion preserves original sample dry matter."""
    converted = standard_feed.to_dry_matter_basis()

    assert converted.basis == "dry_matter"
    assert converted.original_dry_matter_percent == 90.0


def test_conversion_returns_new_object(standard_feed):
    """Changing basis does not modify the original object."""
    converted = standard_feed.to_dry_matter_basis()

    assert converted is not standard_feed
    assert standard_feed.basis == "as_fed"
    assert standard_feed.dry_matter_percent == 90.0


def test_zero_dry_matter_conversion():
    """Conversion to DM basis is undefined at zero dry matter."""
    feed = proximate_analysis(0, 0, 0, 0, 0)

    with pytest.raises(
        ScientificDomainError,
        match="Cannot convert a zero dry matter sample",
    ):
        feed.to_dry_matter_basis()


def test_dry_matter_basis_idempotence(standard_feed):
    """Repeated DM-basis conversion returns the same object."""
    converted = standard_feed.to_dry_matter_basis()

    assert converted.to_dry_matter_basis() is converted


def test_as_fed_basis_idempotence(standard_feed):
    """Repeated as-fed conversion returns the same object."""
    assert standard_feed.to_as_fed_basis() is standard_feed


# ============================================================
# 12. Reverse and round-trip conversion
# ============================================================


@pytest.mark.parametrize(
    "field, expected",
    [
        ("dry_matter_percent", 80.0),
        ("moisture_percent", 20.0),
        ("crude_protein_percent", 16.0),
        ("ether_extract_percent", 4.0),
        ("crude_fibre_percent", 8.0),
        ("ash_percent", 6.4),
        ("nitrogen_free_extract_percent", 45.6),
        ("organic_matter_percent", 73.6),
        ("total_carbohydrate_percent", 53.6),
        ("composition_total_percent", 100.0),
    ],
)
def test_reverse_basis_conversion(field, expected):
    """Restore independently specified DM-basis composition."""
    feed = ProximateComposition(
        100,
        20,
        5,
        10,
        8,
        basis="dry_matter",
        original_dry_matter_percent=80,
    )

    restored = feed.to_as_fed_basis()

    assert getattr(restored, field) == pytest.approx(
        expected,
        abs=ABS_TOLERANCE,
        rel=0,
    )


@pytest.mark.parametrize(
    "values",
    [
        (90, 18, 4, 7, 6),
        (100, 20, 5, 10, 8),
        (80, 30, 10, 25, 15),
        (25, 4, 1, 7, 2),
        (88.5, 16.2, 3.7, 8.4, 5.6),
        (0.01, 0.002, 0.001, 0.003, 0.001),
        (1, 0.2, 0.1, 0.3, 0.1),
    ],
)
def test_round_trip_conversion(values):
    """Round-trip conversion preserves the original composition."""
    original = proximate_analysis(*values)

    restored = original.to_dry_matter_basis().to_as_fed_basis()

    assert restored.basis == "as_fed"

    assert restored.original_dry_matter_percent == (
        original.original_dry_matter_percent
    )

    for field in MEASURED_FIELDS + DERIVED_FIELDS:
        assert getattr(restored, field) == pytest.approx(
            getattr(original, field),
            abs=ABS_TOLERANCE,
            rel=0,
        )


# ============================================================
# 13. Mathematical consistency
# ============================================================


@pytest.mark.parametrize(
    "values",
    [
        (90, 18, 4, 7, 6),
        (100, 20, 5, 10, 8),
        (80, 30, 10, 25, 15),
        (25, 4, 1, 7, 2),
        (88.5, 16.2, 3.7, 8.4, 5.6),
    ],
)
@pytest.mark.parametrize("basis", ["as_fed", "dry_matter"])
def test_mathematical_consistency(values, basis):
    """Verify conventional proximate composition identities."""
    feed = proximate_analysis(*values)

    if basis == "dry_matter":
        feed = feed.to_dry_matter_basis()

    assert fsum((feed.moisture_percent, feed.dry_matter_percent)) == pytest.approx(
        100.0, abs=ABS_TOLERANCE, rel=0
    )

    assert fsum((feed.organic_matter_percent, feed.ash_percent)) == pytest.approx(
        feed.dry_matter_percent,
        abs=ABS_TOLERANCE,
        rel=0,
    )

    assert fsum(
        (
            feed.crude_fibre_percent,
            feed.nitrogen_free_extract_percent,
        )
    ) == pytest.approx(
        feed.total_carbohydrate_percent,
        abs=ABS_TOLERANCE,
        rel=0,
    )

    assert fsum(
        (
            feed.crude_protein_percent,
            feed.ether_extract_percent,
            feed.total_carbohydrate_percent,
        )
    ) == pytest.approx(
        feed.organic_matter_percent,
        abs=ABS_TOLERANCE,
        rel=0,
    )

    assert feed.composition_total_percent == pytest.approx(
        100.0,
        abs=ABS_TOLERANCE,
        rel=0,
    )


# ============================================================
# 14. Floating-point stability
# ============================================================


def test_floating_point_component_balance():
    """Allow insignificant floating-point representation errors."""
    feed = proximate_analysis(
        0.3,
        0.1,
        0.2,
        0,
        0,
    )

    assert feed.nitrogen_free_extract_percent == 0.0

    converted = feed.to_dry_matter_basis()

    assert converted.composition_total_percent == pytest.approx(
        100.0,
        abs=ABS_TOLERANCE,
        rel=0,
    )


@pytest.mark.parametrize(
    "dm",
    [1.0e-12, 1.0e-100, 1.0e-300],
)
def test_very_small_positive_dry_matter(dm):
    """Convert very small positive DM without intermediate overflow."""
    feed = proximate_analysis(
        dm,
        dm * 0.25,
        dm * 0.125,
        dm * 0.25,
        dm * 0.125,
    )

    converted = feed.to_dry_matter_basis()

    assert converted.crude_protein_percent == pytest.approx(25.0)
    assert converted.ether_extract_percent == pytest.approx(12.5)
    assert converted.crude_fibre_percent == pytest.approx(25.0)
    assert converted.ash_percent == pytest.approx(12.5)
    assert converted.nitrogen_free_extract_percent == pytest.approx(25.0)

    restored = converted.to_as_fed_basis()

    for field in MEASURED_FIELDS:
        assert getattr(restored, field) == pytest.approx(
            getattr(feed, field),
            rel=1.0e-12,
            abs=0,
        )


def test_small_dry_matter_excess_is_rejected():
    """Do not allow absolute tolerance to hide impossible balance."""
    with pytest.raises(ScientificDomainError):
        proximate_analysis(
            1.0e-12,
            1.0e-12,
            1.0e-12,
            0,
            0,
        )


def test_smallest_positive_dry_matter():
    """Avoid overflow when normalising a subnormal DM value."""
    dm = float.fromhex("0x0.0000000000001p-1022")

    feed = proximate_analysis(dm, dm, 0, 0, 0)
    converted = feed.to_dry_matter_basis()

    assert converted.crude_protein_percent == 100.0
    assert converted.nitrogen_free_extract_percent == 0.0
    assert converted.original_dry_matter_percent == dm
