"""Test the AnSciPy scientific registry validation infrastructure."""

import importlib.util
import runpy
import shutil
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]

VALIDATOR_PATH = ROOT / "scripts" / "validate_registry.py"

SPEC = importlib.util.spec_from_file_location(
    "anscipy_registry_validator",
    VALIDATOR_PATH,
)

validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


@pytest.fixture
def isolated_registry(tmp_path, monkeypatch):
    """Create a controlled registry for synthetic validation tests."""
    registry_path = tmp_path / "registry"
    registry_path.mkdir()

    for source in (ROOT / "registry").glob("*.yaml"):
        shutil.copy2(
            source,
            registry_path / source.name,
        )

    references_path = registry_path / "references.yaml"

    reference_data = yaml.safe_load(references_path.read_text(encoding="utf-8"))

    for reference in reference_data["references"]:
        reference["verification_status"] = "pending_review"
        reference.pop("verified_sections", None)

    references_path.write_text(
        yaml.safe_dump(
            reference_data,
            sort_keys=False,
            allow_unicode=True,
        ),
        encoding="utf-8",
    )

    equations_path = registry_path / "equations.yaml"

    equation_data = yaml.safe_load(equations_path.read_text(encoding="utf-8"))

    for equation in equation_data["equations"]:
        equation["scientific_status"] = "pending_review"
        equation.pop("verification_evidence", None)
        equation["applicability_evidence"]["evidence_status"]["source_verification"] = (
            "pending"
        )

    equations_path.write_text(
        yaml.safe_dump(
            equation_data,
            sort_keys=False,
            allow_unicode=True,
        ),
        encoding="utf-8",
    )

    review_directory = tmp_path / "research" / "validation" / "equation_reviews"

    review_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    monkeypatch.setattr(
        validator,
        "REGISTRY",
        registry_path,
    )

    return registry_path


def read_registry(registry_path, filename):
    """Read a temporary registry."""
    path = registry_path / filename

    with path.open(encoding="utf-8") as file:
        return yaml.safe_load(file)


def write_registry(registry_path, filename, data):
    """Write a temporary registry."""
    path = registry_path / filename

    with path.open("w", encoding="utf-8") as file:
        yaml.safe_dump(
            data,
            file,
            sort_keys=False,
            allow_unicode=True,
        )


@pytest.mark.parametrize(
    "value",
    [
        0,
        1,
        -1,
        100,
        0.5,
        -0.5,
        1e-10,
        1e300,
        -1e300,
    ],
)
def test_finite_number_acceptance(value):
    """Accept finite numerical scalars."""
    assert validator.is_finite_number(value)


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        None,
        "10",
        [],
        {},
        1 + 2j,
        float("nan"),
        float("inf"),
        float("-inf"),
        10**1000,
    ],
)
def test_finite_number_rejection(value):
    """Reject invalid or non-finite numerical values."""
    assert not validator.is_finite_number(value)


def test_valid_registry_loading(isolated_registry):
    """Load a valid scientific registry."""
    data = validator.load_registry("domains.yaml")

    assert data["project"] == "AnSciPy"
    assert data["schema_version"] == "1.0"
    assert isinstance(data["domains"], list)


def test_missing_registry_file(isolated_registry):
    """Reject a missing registry file."""
    with pytest.raises(FileNotFoundError):
        validator.load_registry("missing.yaml")


def test_malformed_yaml(isolated_registry):
    """Reject malformed YAML syntax."""
    path = isolated_registry / "malformed.yaml"

    path.write_text(
        "project: [AnSciPy",
        encoding="utf-8",
    )

    with pytest.raises(yaml.YAMLError):
        validator.load_registry("malformed.yaml")


@pytest.mark.parametrize(
    "data",
    [
        None,
        [],
        "AnSciPy",
        100,
        True,
    ],
)
def test_invalid_registry_structure(isolated_registry, data):
    """Reject registry documents that are not mappings."""
    write_registry(
        isolated_registry,
        "invalid.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Invalid registry"):
        validator.load_registry("invalid.yaml")


@pytest.mark.parametrize(
    "project",
    [
        "AnimalPy",
        "OtherProject",
        "",
        None,
    ],
)
def test_invalid_project_name(isolated_registry, project):
    """Reject incorrect registry project identifiers."""
    data = read_registry(
        isolated_registry,
        "domains.yaml",
    )

    data["project"] = project

    write_registry(
        isolated_registry,
        "domains.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Invalid project name"):
        validator.load_registry("domains.yaml")


@pytest.mark.parametrize(
    "version",
    [
        "0.9",
        "2.0",
        1.0,
        None,
        "",
    ],
)
def test_invalid_schema_version(isolated_registry, version):
    """Reject unsupported registry schema versions."""
    data = read_registry(
        isolated_registry,
        "domains.yaml",
    )

    data["schema_version"] = version

    write_registry(
        isolated_registry,
        "domains.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Unsupported schema"):
        validator.load_registry("domains.yaml")


def test_unique_identifiers():
    """Accept unique registry identifiers."""
    records = [
        {"id": "REF-0001"},
        {"id": "REF-0002"},
    ]

    validator.validate_unique(records, "id")


def test_duplicate_identifiers():
    """Reject duplicate registry identifiers."""
    records = [
        {"id": "REF-0001"},
        {"id": "REF-0001"},
    ]

    with pytest.raises(ValueError, match="Duplicate values"):
        validator.validate_unique(records, "id")


def test_valid_scientific_domains(isolated_registry):
    """Validate the configured scientific domain registry."""
    assert validator.validate_domains() == 30


def test_valid_species_registry(isolated_registry):
    """Validate the configured animal species registry."""
    data = read_registry(
        isolated_registry,
        "species.yaml",
    )

    assert validator.validate_species() == len(data["species"])


def test_valid_scientific_records(isolated_registry):
    """Validate all configured scientific relationships."""
    counts = validator.validate_scientific_records()

    assert counts["references"] > 0
    assert counts["equations"] > 0
    assert counts["functions"] > 0
    assert counts["validations"] > 0
    assert counts["benchmark_cases"] > 0


def test_iso_6490_calculation_registry_records():
    """Register the titration calculation and synthetic arithmetic cases."""
    functions = yaml.safe_load(
        (ROOT / "registry" / "functions.yaml").read_text(encoding="utf-8")
    )["functions"]
    validations = yaml.safe_load(
        (ROOT / "registry" / "validation.yaml").read_text(encoding="utf-8")
    )["validations"]
    function = next(item for item in functions if item["id"] == "FN-D02-0006")
    validation = next(item for item in validations if item["id"] == "VAL-D02-0006")

    assert function["name"] == "iso_6490_calcium_g_per_kg"
    assert function["module"] == "anscipy.laboratory.iso_6490"
    assert function["equation_ids"] == ["EQ-D02-0006"]
    assert function["parameters"] == [
        "titre_volume_ml",
        "permanganate_equivalent_concentration_mol_per_l",
        "sample_mass_g",
        "aliquot_volume_ml",
    ]
    assert function["return_type"] == "float"
    assert validation["function_id"] == function["id"]
    assert validation["data_origin"] == "synthetic"
    assert [case["expected"] for case in validation["cases"]] == [
        40.08,
        80.16,
        400.299,
    ]
    assert not any(item["id"] == "FN-D02-0007" for item in functions)


@pytest.mark.parametrize(
    "tolerance",
    [
        -1,
        -1e-10,
        True,
        False,
        None,
        "0.01",
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_benchmark_tolerance(
    isolated_registry,
    tolerance,
):
    """Reject invalid benchmark tolerances."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    data["validations"][0]["absolute_tolerance"] = tolerance

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Benchmark absolute tolerance",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "tolerance",
    [0, 1e-10, 0.001],
)
def test_valid_benchmark_tolerance(
    isolated_registry,
    tolerance,
):
    """Accept finite non-negative tolerances."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    data["validations"][0]["absolute_tolerance"] = tolerance

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    validator.validate_scientific_records()


@pytest.mark.parametrize(
    "expected",
    [
        True,
        False,
        None,
        "90",
        [],
        {},
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_scalar_expected_result(
    isolated_registry,
    expected,
):
    """Reject invalid scalar benchmark expectations."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    data["validations"][0]["cases"][0]["expected"] = expected

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Scalar benchmark must contain",
    ):
        validator.validate_scientific_records()


def get_record(data, collection, record_id):
    """Retrieve a registry record using its stable identifier."""
    return next(record for record in data[collection] if record["id"] == record_id)


def update_record(
    registry_path,
    filename,
    collection,
    record_id,
    field,
    value,
):
    """Modify one field in an isolated registry record."""
    data = read_registry(registry_path, filename)

    record = get_record(data, collection, record_id)
    record[field] = value

    write_registry(registry_path, filename, data)


# ============================================================
# Scientific domain integrity
# ============================================================


def test_incorrect_domain_count(isolated_registry):
    """Reject an incomplete scientific domain registry."""
    data = read_registry(
        isolated_registry,
        "domains.yaml",
    )

    data["domains"].pop()

    write_registry(
        isolated_registry,
        "domains.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Expected 30"):
        validator.validate_domains()


@pytest.mark.parametrize(
    "field",
    ["id", "module"],
)
def test_duplicate_domain_fields(
    isolated_registry,
    field,
):
    """Reject duplicate domain identifiers and modules."""
    data = read_registry(
        isolated_registry,
        "domains.yaml",
    )

    data["domains"][1][field] = data["domains"][0][field]

    write_registry(
        isolated_registry,
        "domains.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Duplicate values"):
        validator.validate_domains()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "id",
            "D99",
            "Unexpected domain identifiers",
        ),
        (
            "name",
            "",
            "Domain name cannot be empty",
        ),
        (
            "name",
            "   ",
            "Domain name cannot be empty",
        ),
        (
            "module",
            "invalid-module",
            "Invalid Python module name",
        ),
        (
            "module",
            "123module",
            "Invalid Python module name",
        ),
    ],
)
def test_invalid_domain_record(
    isolated_registry,
    field,
    value,
    message,
):
    """Reject invalid scientific domain specifications."""
    update_record(
        isolated_registry,
        "domains.yaml",
        "domains",
        "D01",
        field,
        value,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_domains()


# ============================================================
# Animal species registry integrity
# ============================================================


@pytest.mark.parametrize(
    "species",
    [None, [], {}, "cattle"],
)
def test_invalid_species_collection(
    isolated_registry,
    species,
):
    """Reject empty or invalid species collections."""
    data = read_registry(
        isolated_registry,
        "species.yaml",
    )

    data["species"] = species

    write_registry(
        isolated_registry,
        "species.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Species registry cannot be empty",
    ):
        validator.validate_species()


@pytest.mark.parametrize(
    "field",
    ["id", "scientific_name"],
)
def test_duplicate_species_fields(
    isolated_registry,
    field,
):
    """Reject duplicate species identifiers and names."""
    data = read_registry(
        isolated_registry,
        "species.yaml",
    )

    data["species"][1][field] = data["species"][0][field]

    write_registry(
        isolated_registry,
        "species.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Duplicate values"):
        validator.validate_species()


@pytest.mark.parametrize(
    "field",
    [
        "common_name",
        "taxonomic_class",
        "digestive_group",
        "tags",
    ],
)
def test_missing_species_field(
    isolated_registry,
    field,
):
    """Reject incomplete species specifications."""
    data = read_registry(
        isolated_registry,
        "species.yaml",
    )

    del data["species"][0][field]

    write_registry(
        isolated_registry,
        "species.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Missing species fields",
    ):
        validator.validate_species()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "id",
            "INVALID",
            "Invalid species identifier",
        ),
        (
            "common_name",
            "",
            "Invalid species field",
        ),
        (
            "common_name",
            None,
            "Invalid species field",
        ),
        (
            "taxonomic_class",
            " ",
            "Invalid species field",
        ),
        (
            "digestive_group",
            "unknown_group",
            "Unknown digestive group",
        ),
        (
            "tags",
            [],
            "Species must have classification tags",
        ),
        (
            "tags",
            "livestock",
            "Species must have classification tags",
        ),
        (
            "tags",
            [""],
            "Invalid species classification tag",
        ),
        (
            "tags",
            [123],
            "Invalid species classification tag",
        ),
    ],
)
def test_invalid_species_record(
    isolated_registry,
    field,
    value,
    message,
):
    """Reject invalid animal species classifications."""
    update_record(
        isolated_registry,
        "species.yaml",
        "species",
        "SP-0001",
        field,
        value,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_species()


# ============================================================
# Scientific identifier integrity
# ============================================================


@pytest.mark.parametrize(
    "filename, collection",
    [
        ("references.yaml", "references"),
        ("equations.yaml", "equations"),
        ("functions.yaml", "functions"),
        ("validation.yaml", "validations"),
    ],
)
def test_duplicate_scientific_identifiers(
    isolated_registry,
    filename,
    collection,
):
    """Reject duplicate scientific record identifiers."""
    data = read_registry(
        isolated_registry,
        filename,
    )

    data[collection].append(data[collection][0].copy())

    write_registry(
        isolated_registry,
        filename,
        data,
    )

    with pytest.raises(ValueError, match="Duplicate values"):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "filename, collection",
    [
        ("references.yaml", "references"),
        ("equations.yaml", "equations"),
        ("functions.yaml", "functions"),
        ("validation.yaml", "validations"),
    ],
)
def test_malformed_scientific_identifiers(
    isolated_registry,
    filename,
    collection,
):
    """Reject malformed scientific record identifiers."""
    data = read_registry(
        isolated_registry,
        filename,
    )

    data[collection][0]["id"] = "INVALID-ID"

    write_registry(
        isolated_registry,
        filename,
        data,
    )

    with pytest.raises(ValueError, match="Invalid identifier"):
        validator.validate_scientific_records()


# ============================================================
# Scientific reference and equation relationships
# ============================================================


def test_unknown_reference_domain(isolated_registry):
    """Reject references assigned to unknown domains."""
    update_record(
        isolated_registry,
        "references.yaml",
        "references",
        "REF-0001",
        "domains",
        ["D99"],
    )

    with pytest.raises(
        ValueError,
        match="Unknown reference domain",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "domain_id",
            "D99",
            "Unknown equation domain",
        ),
        (
            "domain_id",
            "D19",
            "Equation domain identifier mismatch",
        ),
        (
            "reference_ids",
            [],
            "Equation has no scientific reference",
        ),
        (
            "reference_ids",
            ["REF-9999"],
            "Unknown equation reference",
        ),
        (
            "expression",
            "",
            "Equation expression is empty",
        ),
        (
            "expression",
            "   ",
            "Equation expression is empty",
        ),
    ],
)
def test_invalid_equation_relationship(
    isolated_registry,
    field,
    value,
    message,
):
    """Reject invalid scientific equation relationships."""
    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        field,
        value,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_scientific_records()


# ============================================================
# Scientific function integrity
# ============================================================


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "domain_id",
            "D99",
            "Unknown function domain",
        ),
        (
            "domain_id",
            "D19",
            "Function domain identifier mismatch",
        ),
        (
            "name",
            "invalid-function",
            "Invalid function name",
        ),
        (
            "equation_ids",
            [],
            "Function has no scientific equation",
        ),
        (
            "equation_ids",
            ["EQ-D20-9999"],
            "Unknown function equation",
        ),
    ],
)
def test_invalid_function_record(
    isolated_registry,
    field,
    value,
    message,
):
    """Reject invalid computational function specifications."""
    update_record(
        isolated_registry,
        "functions.yaml",
        "functions",
        "FN-D20-0001",
        field,
        value,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_scientific_records()


def test_function_equation_domain_mismatch(
    isolated_registry,
):
    """Reject equations belonging to another scientific domain."""
    data = read_registry(
        isolated_registry,
        "equations.yaml",
    )

    equation = get_record(
        data,
        "equations",
        "EQ-D20-0001",
    ).copy()

    equation["id"] = "EQ-D19-9999"
    equation["domain_id"] = "D19"

    data["equations"].append(equation)

    write_registry(
        isolated_registry,
        "equations.yaml",
        data,
    )

    update_record(
        isolated_registry,
        "functions.yaml",
        "functions",
        "FN-D20-0001",
        "equation_ids",
        ["EQ-D19-9999"],
    )

    with pytest.raises(
        ValueError,
        match="Function equation domain mismatch",
    ):
        validator.validate_scientific_records()


# ============================================================
# Scientific validation relationships
# ============================================================


@pytest.mark.parametrize(
    "field, value, message",
    [
        (
            "function_id",
            "FN-D20-9999",
            "Unknown validation function",
        ),
        (
            "equation_id",
            "EQ-D20-9999",
            "Validation equation mismatch",
        ),
        (
            "equation_id",
            123,
            "Invalid validation equation identifier",
        ),
        (
            "id",
            "VAL-D19-0001",
            "Validation domain identifier mismatch",
        ),
        (
            "cases",
            [],
            "Validation has no benchmark cases",
        ),
    ],
)
def test_invalid_validation_record(
    isolated_registry,
    field,
    value,
    message,
):
    """Reject invalid scientific validation relationships."""
    update_record(
        isolated_registry,
        "validation.yaml",
        "validations",
        "VAL-D20-0001",
        field,
        value,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "include_both",
    [True, False],
)
def test_invalid_equation_specification(
    isolated_registry,
    include_both,
):
    """Require exactly one equation specification format."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0001",
    )

    if include_both:
        record["equation_ids"] = [record["equation_id"]]
    else:
        del record["equation_id"]

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Validation must define either equation_id",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "equation_ids, message",
    [
        (
            [],
            "Validation has no scientific equations",
        ),
        (
            None,
            "Validation has no scientific equations",
        ),
        (
            "EQ-D20-0002",
            "Validation has no scientific equations",
        ),
        (
            [123],
            "Invalid validation equation identifier",
        ),
        (
            ["EQ-D20-0002", "EQ-D20-0002"],
            "Duplicate validation equation identifiers",
        ),
        (
            ["EQ-D20-9999"],
            "Validation equation mismatch",
        ),
        (
            ["EQ-D20-0002"],
            "Structured validation must cover all",
        ),
    ],
)
def test_invalid_multiple_equation_specification(
    isolated_registry,
    equation_ids,
    message,
):
    """Reject invalid multiple-equation benchmark definitions."""
    update_record(
        isolated_registry,
        "validation.yaml",
        "validations",
        "VAL-D20-0025",
        "equation_ids",
        equation_ids,
    )

    with pytest.raises(ValueError, match=message):
        validator.validate_scientific_records()


def test_duplicate_benchmark_names(isolated_registry):
    """Reject duplicate benchmark case names."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0001",
    )

    record["cases"].append(record["cases"][0].copy())

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(ValueError, match="Duplicate values"):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "extra_parameter",
    [True, False],
)
def test_benchmark_parameter_mismatch(
    isolated_registry,
    extra_parameter,
):
    """Reject missing or unexpected benchmark parameters."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0001",
    )

    inputs = record["cases"][0]["inputs"]

    if extra_parameter:
        inputs["unexpected_parameter"] = 10
    else:
        inputs.pop(next(iter(inputs)))

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Benchmark parameter mismatch",
    ):
        validator.validate_scientific_records()


# ============================================================
# Structured benchmark integrity
# ============================================================


@pytest.mark.parametrize(
    "return_fields",
    [None, {}, [], "percent"],
)
def test_invalid_structured_return_fields(
    isolated_registry,
    return_fields,
):
    """Require structured function return specifications."""
    update_record(
        isolated_registry,
        "functions.yaml",
        "functions",
        "FN-D20-0025",
        "return_fields",
        return_fields,
    )

    with pytest.raises(
        ValueError,
        match="Structured function must define return fields",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "expected",
    [90, None, [], "composition"],
)
def test_invalid_structured_expected_type(
    isolated_registry,
    expected,
):
    """Require dictionary-based structured expectations."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0025",
    )

    record["cases"][0]["expected"] = expected

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Structured benchmark must contain a dictionary",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "extra_field",
    [True, False],
)
def test_structured_expected_field_mismatch(
    isolated_registry,
    extra_field,
):
    """Reject missing and unexpected structured fields."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0025",
    )

    expected = record["cases"][0]["expected"]

    if extra_field:
        expected["unexpected_field"] = 10
    else:
        del expected["moisture_percent"]

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Structured benchmark return fields mismatch",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "value",
    [
        -1,
        101,
        True,
        False,
        None,
        "90",
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_invalid_structured_percentage(
    isolated_registry,
    value,
):
    """Reject invalid structured percentage expectations."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0025",
    )

    record["cases"][0]["expected"]["moisture_percent"] = value

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Invalid percentage benchmark field",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "basis",
    ["wet", "DM", None, True, 100],
)
def test_invalid_structured_reporting_basis(
    isolated_registry,
    basis,
):
    """Reject invalid benchmark reporting bases."""
    data = read_registry(
        isolated_registry,
        "validation.yaml",
    )

    record = get_record(
        data,
        "validations",
        "VAL-D20-0025",
    )

    record["cases"][0]["expected"]["basis"] = basis

    write_registry(
        isolated_registry,
        "validation.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Invalid reporting basis",
    ):
        validator.validate_scientific_records()


def test_unsupported_structured_field_unit(
    isolated_registry,
):
    """Reject unsupported structured field units."""
    data = read_registry(
        isolated_registry,
        "functions.yaml",
    )

    record = get_record(
        data,
        "functions",
        "FN-D20-0025",
    )

    record["return_fields"]["moisture_percent"] = "unsupported_unit"

    write_registry(
        isolated_registry,
        "functions.yaml",
        data,
    )

    with pytest.raises(
        ValueError,
        match="Unsupported structured field unit",
    ):
        validator.validate_scientific_records()


def test_unsupported_function_return_type(
    isolated_registry,
):
    """Reject unsupported computational return types."""
    update_record(
        isolated_registry,
        "functions.yaml",
        "functions",
        "FN-D20-0001",
        "return_type",
        "UnsupportedType",
    )

    with pytest.raises(
        ValueError,
        match="Unsupported function return type",
    ):
        validator.validate_scientific_records()


# ============================================================
# Registry command-line interface
# ============================================================


def test_registry_main(
    isolated_registry,
    capsys,
):
    """Verify the registry validation summary."""
    validator.main()

    captured = capsys.readouterr()

    assert "AnSciPy Scientific Registry" in captured.out
    assert "Scientific domains: 30" in captured.out
    assert "Animal taxa:" in captured.out
    assert "Scientific references:" in captured.out
    assert "Scientific equations:" in captured.out
    assert "Function specifications:" in captured.out
    assert "Validation records:" in captured.out
    assert "Benchmark cases:" in captured.out

    assert "All configured registry checks passed." in captured.out

    assert captured.err == ""


def test_registry_script_entry_point(capsys):
    """Verify execution through the script entry point."""
    runpy.run_path(
        str(VALIDATOR_PATH),
        run_name="__main__",
    )

    captured = capsys.readouterr()

    assert "AnSciPy Scientific Registry" in captured.out
    assert "All configured registry checks passed." in captured.out
    assert captured.err == ""


# ============================================================
# Scientific verification status integrity
# ============================================================


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "partially_reviewed",
        "reviewed",
        "revision_required",
    ],
)
def test_valid_reference_verification_status(status):
    """Accept recognised reference verification statuses."""
    record = {
        "id": "REF-0001",
        "verification_status": status,
    }

    result = validator.validate_status(
        record,
        "verification_status",
        validator.REFERENCE_VERIFICATION_STATUSES,
    )

    assert result == status


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "source_verified",
        "revision_required",
        "unsupported",
    ],
)
def test_valid_equation_scientific_status(status):
    """Accept recognised equation scientific statuses."""
    record = {
        "id": "EQ-D20-0001",
        "scientific_status": status,
    }

    result = validator.validate_status(
        record,
        "scientific_status",
        validator.EQUATION_SCIENTIFIC_STATUSES,
    )

    assert result == status


@pytest.mark.parametrize(
    "status",
    [
        None,
        True,
        False,
        100,
        0.5,
        [],
        {},
        "",
        " ",
        "verified",
        "invalid_status",
        "SOURCE_VERIFIED",
    ],
)
@pytest.mark.parametrize(
    "field, allowed_statuses",
    [
        (
            "verification_status",
            validator.REFERENCE_VERIFICATION_STATUSES,
        ),
        (
            "scientific_status",
            validator.EQUATION_SCIENTIFIC_STATUSES,
        ),
    ],
)
def test_invalid_scientific_status(
    status,
    field,
    allowed_statuses,
):
    """Reject unsupported or malformed scientific statuses."""
    record = {
        "id": "TEST-0001",
        field: status,
    }

    with pytest.raises(
        ValueError,
        match=f"Invalid {field}",
    ):
        validator.validate_status(
            record,
            field,
            allowed_statuses,
        )


@pytest.mark.parametrize(
    "field, allowed_statuses",
    [
        (
            "verification_status",
            validator.REFERENCE_VERIFICATION_STATUSES,
        ),
        (
            "scientific_status",
            validator.EQUATION_SCIENTIFIC_STATUSES,
        ),
    ],
)
def test_missing_scientific_status(
    field,
    allowed_statuses,
):
    """Reject records without required scientific statuses."""
    record = {"id": "TEST-0001"}

    with pytest.raises(
        ValueError,
        match=f"Invalid {field}",
    ):
        validator.validate_status(
            record,
            field,
            allowed_statuses,
        )


@pytest.mark.parametrize(
    "status",
    ["partially_reviewed", "reviewed"],
)
def test_reference_status_rejected_for_equation(status):
    """Prevent reference-only statuses on equations."""
    record = {
        "id": "EQ-D20-0001",
        "scientific_status": status,
    }

    with pytest.raises(
        ValueError,
        match="Invalid scientific_status",
    ):
        validator.validate_status(
            record,
            "scientific_status",
            validator.EQUATION_SCIENTIFIC_STATUSES,
        )


@pytest.mark.parametrize(
    "status",
    ["source_verified", "unsupported"],
)
def test_equation_status_rejected_for_reference(status):
    """Prevent equation-only statuses on references."""
    record = {
        "id": "REF-0001",
        "verification_status": status,
    }

    with pytest.raises(
        ValueError,
        match="Invalid verification_status",
    ):
        validator.validate_status(
            record,
            "verification_status",
            validator.REFERENCE_VERIFICATION_STATUSES,
        )


# ============================================================
# Registry-wide scientific status enforcement
# ============================================================


@pytest.mark.parametrize(
    "status",
    [
        None,
        True,
        100,
        [],
        {},
        "",
        "verified",
        "source_verified",
    ],
)
def test_registry_rejects_invalid_reference_status(
    isolated_registry,
    status,
):
    """Reject invalid reference verification statuses."""
    update_record(
        isolated_registry,
        "references.yaml",
        "references",
        "REF-0001",
        "verification_status",
        status,
    )

    with pytest.raises(
        ValueError,
        match="Invalid verification_status",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "status",
    [
        None,
        True,
        100,
        [],
        {},
        "",
        "verified",
        "partially_reviewed",
    ],
)
def test_registry_rejects_invalid_equation_status(
    isolated_registry,
    status,
):
    """Reject invalid equation scientific statuses."""
    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "scientific_status",
        status,
    )

    with pytest.raises(
        ValueError,
        match="Invalid scientific_status",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "filename, collection, record_id, field",
    [
        (
            "references.yaml",
            "references",
            "REF-0001",
            "verification_status",
        ),
        (
            "equations.yaml",
            "equations",
            "EQ-D20-0001",
            "scientific_status",
        ),
    ],
)
def test_registry_rejects_missing_status(
    isolated_registry,
    filename,
    collection,
    record_id,
    field,
):
    """Require scientific status fields in registry records."""
    data = read_registry(
        isolated_registry,
        filename,
    )

    record = get_record(
        data,
        collection,
        record_id,
    )

    del record[field]

    write_registry(
        isolated_registry,
        filename,
        data,
    )

    with pytest.raises(
        ValueError,
        match=f"Invalid {field}",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "partially_reviewed",
        "reviewed",
        "revision_required",
    ],
)
def test_registry_accepts_reference_status(
    isolated_registry,
    status,
):
    """Accept recognised reference status classifications."""
    update_record(
        isolated_registry,
        "references.yaml",
        "references",
        "REF-0001",
        "verification_status",
        status,
    )

    validator.validate_scientific_records()


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "revision_required",
        "unsupported",
    ],
)
def test_registry_accepts_equation_status(
    isolated_registry,
    status,
):
    """Accept recognised non-verified equation statuses."""
    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "scientific_status",
        status,
    )

    validator.validate_scientific_records()


# ============================================================
# Scientific verification evidence integrity
# ============================================================


@pytest.fixture
def scientific_evidence_context(tmp_path):
    """Create an isolated scientific evidence environment."""
    review_directory = tmp_path / "research" / "validation" / "equation_reviews"

    review_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    document = review_directory / "test_review.md"

    document.write_text(
        "# Scientific review\n\nSV-D20-0001\nREF-0001\nEQ-D20-0001\n",
        encoding="utf-8",
    )

    references = {
        "REF-0001": {
            "id": "REF-0001",
            "verification_status": "partially_reviewed",
        }
    }

    equation = {
        "id": "EQ-D20-0001",
        "domain_id": "D20",
        "reference_ids": ["REF-0001"],
        "scientific_status": "source_verified",
        "verification_evidence": [
            {
                "review_id": "SV-D20-0001",
                "reference_id": "REF-0001",
                "review_date": "2026-12-04",
                "evidence_type": "mathematical_derivation",
                "source_locator": "Printed page 84",
                "review_document": (document.relative_to(tmp_path).as_posix()),
            }
        ],
    }

    return equation, references, tmp_path


def test_valid_verification_evidence(
    scientific_evidence_context,
):
    """Accept a structurally valid evidence record."""
    validator.validate_verification_evidence(*scientific_evidence_context)


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "revision_required",
        "unsupported",
    ],
)
def test_unverified_equation_requires_no_evidence(
    scientific_evidence_context,
    status,
):
    """Allow non-verified equations without evidence."""
    equation, references, root = scientific_evidence_context

    equation["scientific_status"] = status
    del equation["verification_evidence"]

    validator.validate_verification_evidence(
        equation,
        references,
        root,
    )


@pytest.mark.parametrize(
    "value",
    [None, [], {}, "", True, 100],
)
def test_missing_verification_evidence(
    scientific_evidence_context,
    value,
):
    """Reject missing or malformed evidence collections."""
    equation, references, root = scientific_evidence_context

    equation["verification_evidence"] = value

    with pytest.raises(
        ValueError,
        match="Missing verification evidence",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "value",
    [None, True, 100, "", []],
)
def test_invalid_verification_evidence_record(
    scientific_evidence_context,
    value,
):
    """Reject evidence records that are not mappings."""
    equation, references, root = scientific_evidence_context

    equation["verification_evidence"] = [value]

    with pytest.raises(
        ValueError,
        match="Invalid evidence record",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "field",
    sorted(validator.VERIFICATION_EVIDENCE_FIELDS),
)
def test_missing_verification_evidence_field(
    scientific_evidence_context,
    field,
):
    """Require every mandatory evidence field."""
    equation, references, root = scientific_evidence_context

    del equation["verification_evidence"][0][field]

    with pytest.raises(
        ValueError,
        match="Missing evidence fields",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "field",
    sorted(validator.VERIFICATION_EVIDENCE_FIELDS),
)
@pytest.mark.parametrize(
    "value",
    [None, True, 100, "", " ", [], {}],
)
def test_invalid_verification_evidence_field(
    scientific_evidence_context,
    field,
    value,
):
    """Reject malformed mandatory evidence fields."""
    equation, references, root = scientific_evidence_context

    equation["verification_evidence"][0][field] = value

    with pytest.raises(
        ValueError,
        match="Invalid evidence field",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


# ============================================================
# Advanced scientific verification evidence validation
# ============================================================


@pytest.mark.parametrize(
    "field, value, error",
    [
        (
            "review_id",
            "INVALID-0001",
            "Invalid review identifier",
        ),
        (
            "review_id",
            "SV-D19-0001",
            "Review domain mismatch",
        ),
        (
            "reference_id",
            "REF-9999",
            "Unknown evidence reference",
        ),
        (
            "review_date",
            "2026-02-30",
            "Invalid review date",
        ),
        (
            "review_date",
            "not-a-date",
            "Invalid review date",
        ),
        (
            "review_date",
            "20261204",
            "Noncanonical review date",
        ),
        (
            "review_date",
            "2026-W49-5",
            "Noncanonical review date",
        ),
        (
            "evidence_type",
            "unsupported_method",
            "Invalid evidence type",
        ),
    ],
)
def test_invalid_evidence_metadata(
    scientific_evidence_context,
    field,
    value,
    error,
):
    """Reject invalid scientific evidence metadata."""
    equation, references, root = scientific_evidence_context

    equation["verification_evidence"][0][field] = value

    with pytest.raises(ValueError, match=error):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


def test_unassociated_evidence_reference(
    scientific_evidence_context,
):
    """Reject references not associated with the equation."""
    equation, references, root = scientific_evidence_context

    references["REF-0002"] = {
        "id": "REF-0002",
        "verification_status": "reviewed",
    }

    equation["verification_evidence"][0]["reference_id"] = "REF-0002"

    with pytest.raises(
        ValueError,
        match="Unassociated evidence reference",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "status",
    [
        "pending_review",
        "under_review",
        "revision_required",
    ],
)
def test_evidence_reference_not_reviewed(
    scientific_evidence_context,
    status,
):
    """Reject references without sufficient review status."""
    equation, references, root = scientific_evidence_context

    references["REF-0001"]["verification_status"] = status

    with pytest.raises(
        ValueError,
        match="Evidence reference has not been reviewed",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "status",
    ["partially_reviewed", "reviewed"],
)
@pytest.mark.parametrize(
    "evidence_type",
    ["direct_equation", "mathematical_derivation"],
)
def test_accepted_evidence_classifications(
    scientific_evidence_context,
    status,
    evidence_type,
):
    """Accept supported review and evidence classifications."""
    equation, references, root = scientific_evidence_context

    references["REF-0001"]["verification_status"] = status

    equation["verification_evidence"][0]["evidence_type"] = evidence_type

    validator.validate_verification_evidence(
        equation,
        references,
        root,
    )


def test_absent_verification_evidence_key(
    scientific_evidence_context,
):
    """Reject verified equations without an evidence key."""
    equation, references, root = scientific_evidence_context

    del equation["verification_evidence"]

    with pytest.raises(
        ValueError,
        match="Missing verification evidence",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


# ============================================================
# Scientific review document integrity
# ============================================================


def test_absolute_review_document_path(
    scientific_evidence_context,
):
    """Reject absolute scientific review document paths."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0]

    evidence["review_document"] = str((root / evidence["review_document"]).resolve())

    with pytest.raises(
        ValueError,
        match="Absolute review document path",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "path",
    [
        "outside_review.md",
        "research/private/restricted_review.md",
        "research/validation/equation_reviews/../../../outside.md",
    ],
)
def test_invalid_review_document_location(
    scientific_evidence_context,
    path,
):
    """Reject review documents outside the approved directory."""
    equation, references, root = scientific_evidence_context

    equation["verification_evidence"][0]["review_document"] = path

    with pytest.raises(
        ValueError,
        match="Invalid review document location",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "suffix",
    [".txt", ".pdf", ".yaml"],
)
def test_invalid_review_document_format(
    scientific_evidence_context,
    suffix,
):
    """Require Markdown scientific review documents."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0]

    document = (root / evidence["review_document"]).with_suffix(suffix)

    document.write_text(
        "Scientific evidence",
        encoding="utf-8",
    )

    evidence["review_document"] = document.relative_to(root).as_posix()

    with pytest.raises(
        ValueError,
        match="Invalid review document format",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


def test_missing_review_document(
    scientific_evidence_context,
):
    """Reject evidence pointing to a missing document."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0]

    document = root / evidence["review_document"]

    document.unlink()

    with pytest.raises(
        ValueError,
        match="Missing review document",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


@pytest.mark.parametrize(
    "identifier",
    [
        "EQ-D20-0001",
        "REF-0001",
        "SV-D20-0001",
    ],
)
def test_review_document_missing_identifier(
    scientific_evidence_context,
    identifier,
):
    """Require scientific identifiers in review documents."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0]

    document = root / evidence["review_document"]

    content = document.read_text(encoding="utf-8")

    document.write_text(
        content.replace(identifier, ""),
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match=f"Review document missing {identifier}",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


def test_duplicate_verification_evidence(
    scientific_evidence_context,
):
    """Reject duplicate scientific evidence records."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0]

    equation["verification_evidence"].append(evidence.copy())

    with pytest.raises(
        ValueError,
        match="Duplicate verification evidence",
    ):
        validator.validate_verification_evidence(
            equation,
            references,
            root,
        )


def test_multiple_distinct_verification_evidence(
    scientific_evidence_context,
):
    """Accept multiple distinct supporting evidence records."""
    equation, references, root = scientific_evidence_context

    evidence = equation["verification_evidence"][0].copy()

    evidence["source_locator"] = "Printed page 85"

    equation["verification_evidence"].append(evidence)

    validator.validate_verification_evidence(
        equation,
        references,
        root,
    )


# ============================================================
# Registry-wide scientific verification evidence enforcement
# ============================================================


@pytest.fixture
def verified_equation_registry(isolated_registry):
    """Create a synthetic source-verified equation registry."""
    project_root = isolated_registry.parent

    review_directory = project_root / "research" / "validation" / "equation_reviews"

    review_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    document = review_directory / "synthetic_review.md"

    document.write_text(
        "# Synthetic scientific review\n\nSV-D20-9999\nREF-0001\nEQ-D20-0001\n",
        encoding="utf-8",
    )

    evidence = {
        "review_id": "SV-D20-9999",
        "reference_id": "REF-0001",
        "review_date": "2026-12-04",
        "evidence_type": "mathematical_derivation",
        "source_locator": "Synthetic test locator",
        "review_document": (document.relative_to(project_root).as_posix()),
    }

    update_record(
        isolated_registry,
        "references.yaml",
        "references",
        "REF-0001",
        "verification_status",
        "partially_reviewed",
    )

    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "scientific_status",
        "source_verified",
    )

    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "applicability_evidence",
        {
            **get_record(
                read_registry(isolated_registry, "equations.yaml"),
                "equations",
                "EQ-D20-0001",
            )["applicability_evidence"],
            "evidence_status": {
                **get_record(
                    read_registry(isolated_registry, "equations.yaml"),
                    "equations",
                    "EQ-D20-0001",
                )["applicability_evidence"]["evidence_status"],
                "source_verification": "verified",
            },
        },
    )

    update_record(
        isolated_registry,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "verification_evidence",
        [evidence],
    )

    return isolated_registry, document


def test_registry_accepts_valid_verification_evidence(
    verified_equation_registry,
):
    """Accept a verified equation with traceable evidence."""
    validator.validate_scientific_records()


@pytest.mark.parametrize(
    "value",
    [None, [], {}, "", True, 100],
)
def test_registry_rejects_missing_verification_evidence(
    verified_equation_registry,
    value,
):
    """Reject verified equations without valid evidence."""
    registry_path, _ = verified_equation_registry

    update_record(
        registry_path,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "verification_evidence",
        value,
    )

    with pytest.raises(
        ValueError,
        match="Missing verification evidence",
    ):
        validator.validate_scientific_records()


def test_registry_rejects_unreviewed_evidence_reference(
    verified_equation_registry,
):
    """Reject verification based on an unreviewed source."""
    registry_path, _ = verified_equation_registry

    update_record(
        registry_path,
        "references.yaml",
        "references",
        "REF-0001",
        "verification_status",
        "pending_review",
    )

    with pytest.raises(
        ValueError,
        match="Evidence reference has not been reviewed",
    ):
        validator.validate_scientific_records()


def test_registry_rejects_missing_review_document(
    verified_equation_registry,
):
    """Reject verified equations with missing review documents."""
    _, document = verified_equation_registry

    document.unlink()

    with pytest.raises(
        ValueError,
        match="Missing review document",
    ):
        validator.validate_scientific_records()


@pytest.mark.parametrize(
    "identifier",
    [
        "SV-D20-9999",
        "REF-0001",
        "EQ-D20-0001",
    ],
)
def test_registry_rejects_incomplete_review_document(
    verified_equation_registry,
    identifier,
):
    """Reject review documents missing required identifiers."""
    _, document = verified_equation_registry

    content = document.read_text(encoding="utf-8")

    document.write_text(
        content.replace(identifier, ""),
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match=f"Review document missing {identifier}",
    ):
        validator.validate_scientific_records()


def test_registry_accepts_equation_returned_to_pending_review(
    verified_equation_registry,
):
    """Permit withdrawal of a scientific verification claim."""
    registry_path, document = verified_equation_registry

    update_record(
        registry_path,
        "equations.yaml",
        "equations",
        "EQ-D20-0001",
        "scientific_status",
        "pending_review",
    )

    equation_data = read_registry(registry_path, "equations.yaml")
    equation = get_record(equation_data, "equations", "EQ-D20-0001")
    equation["applicability_evidence"]["evidence_status"]["source_verification"] = (
        "pending"
    )
    write_registry(registry_path, "equations.yaml", equation_data)

    document.unlink()

    validator.validate_scientific_records()


# ============================================================
# Scientific registry fixture isolation
# ============================================================


def test_isolated_reference_statuses_are_normalised(
    isolated_registry,
):
    """Keep synthetic reference tests independent of real reviews."""
    data = yaml.safe_load(
        (isolated_registry / "references.yaml").read_text(encoding="utf-8")
    )

    for reference in data["references"]:
        assert reference["verification_status"] == "pending_review"
        assert "verified_sections" not in reference


def test_isolated_equation_statuses_are_normalised(
    isolated_registry,
):
    """Keep synthetic equation tests independent of real evidence."""
    data = yaml.safe_load(
        (isolated_registry / "equations.yaml").read_text(encoding="utf-8")
    )

    for equation in data["equations"]:
        assert equation["scientific_status"] == "pending_review"
        assert "verification_evidence" not in equation


def test_isolated_review_directory_exists(
    isolated_registry,
):
    """Provide a separate directory for synthetic evidence."""
    directory = (
        isolated_registry.parent / "research" / "validation" / "equation_reviews"
    )

    assert directory.is_dir()
    assert not list(directory.iterdir())


def test_actual_scientific_registry_remains_valid():
    """Validate actual scientific records and their evidence."""
    validator.validate_scientific_records()


def test_actual_registry_is_not_modified(
    isolated_registry,
):
    """Ensure synthetic registry changes do not affect source files."""
    for filename in ("references.yaml", "equations.yaml"):
        source = ROOT / "registry" / filename
        original_content = source.read_bytes()

        temporary = isolated_registry / filename

        assert source.resolve() != temporary.resolve()

        temporary.write_text(
            "synthetic_test: true\n",
            encoding="utf-8",
        )

        assert source.read_bytes() == original_content


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ("remove_matrix", "Missing applicability/evidence matrix schema declaration"),
        ("invalid_date", "Invalid applicability/evidence matrix update date"),
        ("noncanonical_date", "Noncanonical applicability/evidence matrix update date"),
        ("empty_description", "Invalid applicability/evidence matrix description"),
        (
            "empty_promotion_rule",
            "Invalid applicability/evidence matrix promotion_rule",
        ),
        ("status_definitions", "Matrix evidence status definitions disagree"),
    ],
)
def test_registry_validator_rejects_invalid_matrix_header(
    isolated_registry,
    change,
    message,
):
    """The matrix-level declaration must remain complete and canonical."""
    data = read_registry(isolated_registry, "equations.yaml")
    header = data.get("applicability_evidence_matrix")

    if change == "remove_matrix":
        data.pop("applicability_evidence_matrix")
    elif change == "invalid_date":
        header["last_updated"] = None
    elif change == "noncanonical_date":
        header["last_updated"] = "20261217"
    elif change == "empty_description":
        header["description"] = " "
    elif change == "empty_promotion_rule":
        header["promotion_rule"] = ""
    else:
        header["evidence_status_definitions"] = {}

    write_registry(isolated_registry, "equations.yaml", data)

    with pytest.raises(ValueError, match=message):
        validator.validate_scientific_records()
