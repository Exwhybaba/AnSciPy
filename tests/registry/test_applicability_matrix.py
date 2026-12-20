"""Tests for the versioned equation applicability/evidence matrix."""

import copy
import importlib.util
import json
import runpy
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "anscipy_matrix_validator",
    ROOT / "scripts" / "validate_registry.py",
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def load_equations():
    return yaml.safe_load(
        (ROOT / "registry" / "equations.yaml").read_text(encoding="utf-8")
    )


def load_species_ids():
    data = yaml.safe_load(
        (ROOT / "registry" / "species.yaml").read_text(encoding="utf-8")
    )
    return {item["id"] for item in data["species"]}


def test_matrix_covers_all_existing_equations():
    """Every existing equation has complete versioned metadata."""
    data = load_equations()

    assert data["schema_version"] == "1.0"
    assert data["applicability_evidence_matrix"]["schema_version"] == "1.0.0"
    assert len(data["equations"]) == 30

    for equation in data["equations"]:
        validator.validate_applicability_matrix(
            equation,
            load_species_ids(),
            data["applicability_evidence_matrix"]["schema_version"],
        )


def test_existing_source_verification_records_are_preserved():
    """Source status agrees without rewriting original evidence records."""
    data = load_equations()

    for equation in data["equations"]:
        expected = (
            "verified"
            if equation["scientific_status"] == "source_verified"
            else "pending"
        )
        assert (
            equation["applicability_evidence"]["evidence_status"]["source_verification"]
            == expected
        )
        if equation["scientific_status"] == "source_verified":
            assert equation.get("verification_evidence")
        else:
            assert not equation.get("verification_evidence")


def test_iso_6490_equation_remains_pending_without_validation_evidence():
    """Unauthenticated source provenance cannot promote ISO 6490-1 status."""
    data = load_equations()
    equation = next(item for item in data["equations"] if item["id"] == "EQ-D02-0006")
    metadata = equation["applicability_evidence"]

    assert equation["scientific_status"] == "pending_review"
    assert equation["verification_evidence"] == []
    assert metadata["evidence_status"] == {
        "source_verification": "pending",
        "independent_numerical_validation": "pending",
        "laboratory_validation": "pending",
        "experimental_validation": "pending",
        "expert_review": "pending",
    }


def test_other_validation_categories_remain_pending():
    """No computational benchmark status promotes other evidence categories."""
    data = load_equations()
    categories = (
        "independent_numerical_validation",
        "laboratory_validation",
        "experimental_validation",
        "expert_review",
    )

    assert all(
        all(
            equation["applicability_evidence"]["evidence_status"][item] == "pending"
            for item in categories
        )
        for equation in data["equations"]
    )


def test_status_promotion_requires_category_specific_documentation():
    """A status cannot be promoted merely by editing its label."""
    data = load_equations()
    equation = data["equations"][0]
    metadata = equation["applicability_evidence"]
    metadata["evidence_status"]["independent_numerical_validation"] = "validated"

    with pytest.raises(
        ValueError, match="cannot be promoted without supporting evidence"
    ):
        validator.validate_applicability_matrix(
            equation,
            load_species_ids(),
            data["applicability_evidence_matrix"]["schema_version"],
        )


def test_matrix_schema_version_is_explicit_and_checked():
    """Reject unsupported matrix versions and preserve the legacy registry version."""
    data = load_equations()
    assert data["schema_version"] == "1.0"

    with pytest.raises(ValueError, match="Unsupported applicability matrix schema"):
        validator.validate_applicability_matrix(
            data["equations"][0],
            load_species_ids(),
            "2.0.0",
        )


def test_matrix_validator_rejects_missing_metadata_and_fields():
    """A missing matrix record or required field is rejected explicitly."""
    equation = valid_matrix_equation()
    equation.pop("applicability_evidence")
    with pytest.raises(
        ValueError, match="Missing applicability/evidence matrix record"
    ):
        validator.validate_applicability_matrix(equation, load_species_ids(), "1.0.0")

    equation = valid_matrix_equation()
    equation["applicability_evidence"].pop("equation_version")
    with pytest.raises(ValueError, match="Missing applicability/evidence fields"):
        validator.validate_applicability_matrix(equation, load_species_ids(), "1.0.0")


def valid_matrix_equation():
    """Return an isolated valid equation metadata record for negative tests."""
    return copy.deepcopy(load_equations()["equations"][0])


def set_matrix_path(record, path, value):
    """Assign a nested metadata value used by parametrized validator tests."""
    target = record
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = copy.deepcopy(value)


@pytest.mark.parametrize(
    ("path", "value", "message"),
    [
        (("equation_version",), None, "Invalid equation version"),
        (("equation_version",), "1.0", "Invalid equation version"),
        (("classification",), None, "Invalid applicability classification"),
        (("classification",), "universal", "Invalid applicability classification"),
        (("applicable_species_ids",), "SP-0001", "Invalid applicable species list"),
        (("applicable_species_ids",), [1], "Invalid applicable species list"),
        (
            ("applicable_species_ids",),
            ["SP-0001", "SP-0001"],
            "Invalid applicable species list",
        ),
        (("applicable_species_ids",), ["SP-9999"], "Unknown applicable species"),
        (("production_scope",), " ", "Invalid production_scope"),
        (("material_scope",), None, "Invalid material_scope"),
        (("analytical_method",), "", "Invalid analytical_method"),
        (("nutritional_basis",), 1, "Invalid nutritional_basis"),
        (("units",), [], "Invalid units mapping"),
        (("units", "output"), "kg", "Matrix units disagree"),
        (("evidence_status",), [], "Invalid evidence categories"),
        (
            ("evidence_status", "expert_review"),
            "approved",
            "Invalid expert_review status",
        ),
        (("evidence_support",), [], "Invalid evidence support mapping"),
        (("evidence_support", "expert_review"), "none", "Invalid evidence records"),
        (("limitations",), "none", "Invalid matrix limitations"),
        (("limitations",), [""], "Invalid matrix limitations"),
        (
            ("evidence_status", "source_verification"),
            "pending",
            "Source evidence status mismatch",
        ),
        (("change_history",), [], "Missing applicability change history"),
        (("change_history",), "none", "Missing applicability change history"),
        (("change_history",), [{}], "Invalid change history entry"),
        (("change_history", 0, "reason"), " ", "Invalid change history reason"),
        (("change_history", 0, "version"), "1.0", "Invalid history version"),
        (("change_history", 0, "date"), None, "Invalid history date"),
        (("change_history", 0, "date"), "20261217", "Noncanonical history date"),
        (("change_history", 0, "version"), "2.0.0", "Latest history version mismatch"),
        (("last_reviewed",), None, "Invalid last reviewed date"),
        (("last_reviewed",), "20261216", "Last reviewed date mismatch"),
    ],
)
def test_matrix_validator_rejects_invalid_metadata(path, value, message):
    """Reject malformed applicability fields and history records."""
    equation = valid_matrix_equation()
    set_matrix_path(equation, ("applicability_evidence", *path), value)

    with pytest.raises(ValueError, match=message):
        validator.validate_applicability_matrix(equation, load_species_ids(), "1.0.0")


@pytest.mark.parametrize(
    ("record", "message"),
    [
        (None, "Incomplete expert_review evidence"),
        ({"evidence_id": "E1"}, "Incomplete expert_review evidence"),
        (
            {
                "evidence_id": "E1",
                "date": "2026-12-18",
                "description": " ",
                "document": "research/validation/validation_protocol.md",
            },
            "Invalid expert_review evidence fields",
        ),
        (
            {
                "evidence_id": "E1",
                "date": "not-a-date",
                "description": "Test evidence",
                "document": "research/validation/validation_protocol.md",
            },
            "Invalid expert_review evidence date",
        ),
        (
            {
                "evidence_id": "E1",
                "date": "20261217",
                "description": "Test evidence",
                "document": "research/validation/validation_protocol.md",
            },
            "Noncanonical expert_review evidence date",
        ),
        *[
            (
                {
                    "evidence_id": "E1",
                    "date": "2026-12-18",
                    "description": "Test evidence",
                    "document": document,
                },
                "Invalid expert_review evidence document",
            )
            for document in (
                "../validation_protocol.md",
                "research/validation/review.txt",
                "docs/review.md",
                "C:/private/review.md",
            )
        ],
        (
            {
                "evidence_id": "E1",
                "date": "2026-12-18",
                "description": "Test evidence",
                "document": "research/validation/not-present.md",
            },
            "Missing expert_review evidence document",
        ),
    ],
)
def test_matrix_validator_rejects_invalid_evidence_records(record, message):
    """Evidence records need complete fields, canonical dates and safe paths."""
    equation = valid_matrix_equation()
    equation["applicability_evidence"]["evidence_support"]["expert_review"] = [record]

    with pytest.raises(ValueError, match=message):
        validator.validate_applicability_matrix(equation, load_species_ids(), "1.0.0")


def test_matrix_reader_remains_compatible_with_legacy_equation_schema(
    tmp_path,
    monkeypatch,
):
    """The registry loader still accepts the existing schema version 1.0."""
    data = load_equations()
    data.pop("applicability_evidence_matrix")
    for equation in data["equations"]:
        equation.pop("applicability_evidence")
    (tmp_path / "legacy.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False),
        encoding="utf-8",
    )
    monkeypatch.setattr(validator, "REGISTRY", tmp_path)

    loaded = validator.load_registry("legacy.yaml")

    assert loaded["schema_version"] == "1.0"
    assert isinstance(loaded["equations"], list)


def test_human_readable_matrix_is_generated_from_registry():
    """Committed Markdown must exactly match the current registry records."""
    renderer = load_renderer()
    equations = load_equations()
    references = yaml.safe_load(
        (ROOT / "registry" / "references.yaml").read_text(encoding="utf-8")
    )

    assert renderer.OUTPUT_PATH.read_text(encoding="utf-8") == renderer.render_matrix(
        equations,
        references,
    )


def test_matrix_schema_document_is_valid_json():
    """The published JSON Schema remains machine-readable."""
    schema_path = (
        ROOT / "registry" / "schemas" / "applicability-evidence-1.0.0.schema.json"
    )

    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    assert schema["title"] == "AnSciPy Equation Applicability and Evidence Record"
    assert "evidence_status" in schema["required"]


def load_renderer():
    """Load the matrix generator as a module for focused CLI tests."""
    spec = importlib.util.spec_from_file_location(
        "anscipy_matrix_renderer",
        ROOT / "scripts" / "generate_equation_applicability_matrix.py",
    )
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    return renderer


def prepare_renderer_paths(renderer, tmp_path, monkeypatch):
    """Point renderer inputs and outputs at a disposable project tree."""
    registry = tmp_path / "registry"
    docs = tmp_path / "docs" / "scientific"
    registry.mkdir()
    docs.mkdir(parents=True)

    equations_path = registry / "equations.yaml"
    references_path = registry / "references.yaml"
    output_path = docs / "equation_applicability_matrix.md"
    equations_path.write_text(
        yaml.safe_dump(load_equations(), sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    references_path.write_text(
        (ROOT / "registry" / "references.yaml").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    monkeypatch.setattr(renderer, "ROOT", tmp_path)
    monkeypatch.setattr(renderer, "EQUATIONS_PATH", equations_path)
    monkeypatch.setattr(renderer, "REFERENCES_PATH", references_path)
    monkeypatch.setattr(renderer, "OUTPUT_PATH", output_path)
    return output_path


def test_matrix_cell_escapes_table_delimiters_and_line_breaks():
    """Keep metadata from breaking generated Markdown table cells."""
    renderer = load_renderer()

    assert renderer._cell("  a|b\nc  ") == "a\\|b c"


def test_matrix_generator_write_command(tmp_path, monkeypatch, capsys):
    """The write command creates and writes the generated Markdown file."""
    renderer = load_renderer()
    output_path = prepare_renderer_paths(renderer, tmp_path, monkeypatch)
    monkeypatch.setattr(sys, "argv", ["generate_matrix", "--write"])

    renderer.main()

    assert output_path.is_file()
    assert output_path.read_text(encoding="utf-8") == renderer.render_matrix(
        yaml.safe_load(renderer.EQUATIONS_PATH.read_text(encoding="utf-8")),
        yaml.safe_load(renderer.REFERENCES_PATH.read_text(encoding="utf-8")),
    )
    output = capsys.readouterr().out.replace("\\", "/")
    assert "Wrote docs/scientific/equation_applicability_matrix.md" in output


def test_matrix_generator_check_command_accepts_current_output(
    tmp_path,
    monkeypatch,
    capsys,
):
    """The check command accepts an up-to-date generated file."""
    renderer = load_renderer()
    output_path = prepare_renderer_paths(renderer, tmp_path, monkeypatch)
    equations = yaml.safe_load(renderer.EQUATIONS_PATH.read_text(encoding="utf-8"))
    references = yaml.safe_load(renderer.REFERENCES_PATH.read_text(encoding="utf-8"))
    output_path.write_text(
        renderer.render_matrix(equations, references), encoding="utf-8"
    )
    monkeypatch.setattr(sys, "argv", ["generate_matrix", "--check"])

    renderer.main()

    assert "matches registry records" in capsys.readouterr().out


def test_matrix_generator_script_entry_point(capsys, monkeypatch):
    """The executable script entry point runs its check action."""
    monkeypatch.setattr(sys, "argv", ["generate_matrix", "--check"])

    runpy.run_path(
        str(ROOT / "scripts" / "generate_equation_applicability_matrix.py"),
        run_name="__main__",
    )

    assert "matches registry records" in capsys.readouterr().out


@pytest.mark.parametrize("output_text", [None, "stale matrix"])
def test_matrix_generator_check_command_rejects_missing_or_stale_output(
    tmp_path,
    monkeypatch,
    output_text,
):
    """The check command rejects a missing or outdated generated file."""
    renderer = load_renderer()
    output_path = prepare_renderer_paths(renderer, tmp_path, monkeypatch)
    if output_text is not None:
        output_path.write_text(output_text, encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["generate_matrix", "--check"])

    with pytest.raises(SystemExit, match="missing or stale"):
        renderer.main()
