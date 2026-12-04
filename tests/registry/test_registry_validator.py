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
    """Create an isolated copy of the scientific YAML registries."""
    registry_path = tmp_path / "registry"
    registry_path.mkdir()

    for source in (ROOT / "registry").glob("*.yaml"):
        shutil.copy2(source, registry_path / source.name)

    monkeypatch.setattr(validator, "REGISTRY", registry_path)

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
