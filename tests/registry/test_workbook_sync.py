"""Tests for scientific workbook synchronisation."""

import hashlib
import importlib.util
import json
import runpy
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[2]

SCRIPT = ROOT / "scripts" / "sync_scientific_workbook.py"

SPEC = importlib.util.spec_from_file_location(
    "sync_scientific_workbook",
    SCRIPT,
)

sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


@pytest.fixture
def worksheet():
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Scientific references"
    sheet.append(["id", "title"])

    yield sheet

    workbook.close()


@pytest.mark.parametrize(
    "value",
    [
        None,
        True,
        False,
        0,
        42,
        3.14,
        "REF-0001",
        "Scientific reference",
    ],
)
def test_serialise_scalar(value):
    assert sync.serialise_value(value) == value


@pytest.mark.parametrize(
    "value",
    [
        [],
        {},
        ["REF-0001", "REF-0002"],
        {"status": "source_verified"},
        {"evidence": [{"review_id": "SV-D20-0001"}]},
        {"description": "Énergie métabolisable"},
    ],
)
def test_serialise_nested_value(value):
    result = sync.serialise_value(value)

    assert isinstance(result, str)
    assert json.loads(result) == value


@pytest.mark.parametrize(
    "value",
    [
        {"value": float("nan")},
        {"value": float("inf")},
        {"value": float("-inf")},
    ],
)
def test_serialise_rejects_nonfinite_nested_values(value):
    with pytest.raises(ValueError):
        sync.serialise_value(value)


@pytest.mark.parametrize(
    "value",
    [
        "=1+1",
        "=SUM(A1:A5)",
        "+100",
        "-100",
        "@SUM(A1:A5)",
        "#N/A",
    ],
)
def test_write_value_preserves_text(worksheet, value):
    cell = worksheet["A2"]

    sync.write_value(cell, value)

    assert cell.value == value
    assert cell.data_type == "s"


def test_write_value_accepts_excel_text_limit(worksheet):
    value = "x" * 32767

    sync.write_value(worksheet["A2"], value)

    assert worksheet["A2"].value == value


def test_write_value_rejects_excessive_text(worksheet):
    value = "x" * 32768

    with pytest.raises(
        ValueError,
        match="Excel cell text limit exceeded",
    ):
        sync.write_value(worksheet["A2"], value)


def test_get_headers_preserves_existing_order(worksheet):
    records = [
        {
            "title": "Scientific reference",
            "id": "REF-0001",
            "verification_status": "pending_review",
        }
    ]

    assert sync.get_headers(worksheet, records) == [
        "id",
        "title",
        "verification_status",
    ]


def test_get_headers_rejects_duplicates(worksheet):
    worksheet["C1"] = "id"

    with pytest.raises(
        ValueError,
        match="Duplicate headers",
    ):
        sync.get_headers(worksheet, [])


def test_update_registry_sheet(worksheet):
    records = [
        {
            "id": "REF-0001",
            "title": "FAO publication",
            "verification_status": "partially_reviewed",
            "verified_sections": [{"title": "Dry Matter"}],
        },
        {
            "id": "REF-0002",
            "title": "Second publication",
            "verification_status": "pending_review",
        },
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    assert worksheet.max_row == 3
    assert worksheet.max_column == 4
    assert worksheet.freeze_panes == "B2"

    sync.verify_registry_sheet(
        worksheet,
        records,
        headers,
    )


def test_registry_sheet_round_trip(tmp_path, worksheet):
    records = [
        {
            "id": "REF-0001",
            "title": "=1+1",
            "verification_status": "partially_reviewed",
            "verified_sections": [{"title": "Dry Matter"}],
        }
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    destination = tmp_path / "registry.xlsx"

    worksheet.parent.save(destination)

    workbook = load_workbook(destination)

    try:
        sheet = workbook["Scientific references"]

        sync.verify_registry_sheet(
            sheet,
            records,
            headers,
        )

        assert sheet["B2"].data_type == "s"

    finally:
        workbook.close()


def test_verify_registry_sheet_rejects_changed_value(
    worksheet,
):
    records = [
        {
            "id": "REF-0001",
            "title": "Original title",
        }
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    worksheet["B2"] = "Modified title"

    with pytest.raises(
        ValueError,
        match="Value mismatch",
    ):
        sync.verify_registry_sheet(
            worksheet,
            records,
            headers,
        )


def test_update_overview_existing_label(worksheet):
    worksheet.append(["Source verification", "Pending"])

    sync.update_overview_value(
        worksheet,
        "Source verification",
        "In progress",
    )

    assert worksheet["B2"].value == "In progress"
    assert worksheet.max_row == 2


def test_update_overview_new_label(worksheet):
    sync.update_overview_value(
        worksheet,
        "Source-verified equations",
        3,
    )

    assert worksheet["A2"].value == ("Source-verified equations")
    assert worksheet["B2"].value == 3


def test_update_overview_rejects_duplicate_labels(
    worksheet,
):
    worksheet.append(["Source verification", "Pending"])
    worksheet.append(["Source verification", "Reviewed"])

    with pytest.raises(
        ValueError,
        match="Duplicate overview label",
    ):
        sync.update_overview_value(
            worksheet,
            "Source verification",
            "Updated",
        )


def test_update_overview_statistics(worksheet):
    references = [
        {"verification_status": "partially_reviewed"},
        {"verification_status": "pending_review"},
    ]

    equations = [
        {"scientific_status": "source_verified"},
        {"scientific_status": "pending_review"},
        {"scientific_status": "revision_required"},
        {"scientific_status": "under_review"},
    ]

    reference_counts, equation_counts = sync.update_overview(
        worksheet,
        references,
        equations,
    )

    values = dict(
        worksheet.iter_rows(
            min_row=2,
            max_col=2,
            values_only=True,
        )
    )

    assert reference_counts["partially_reviewed"] == 1
    assert equation_counts["source_verified"] == 1

    assert values["Source-verified scientific equations"] == 1

    assert values["Equations pending source verification"] == 1

    assert values["Equations not source verified"] == 3
    assert values["Source verification progress"] == 0.25
    assert values["Independent validation"] == "Not established"


def test_snapshot_worksheet_preserves_formulas(worksheet):
    worksheet.append(["Total", "=1+1"])

    snapshot = sync.snapshot_worksheet(worksheet)

    assert snapshot == (
        ("id", "title"),
        ("Total", "=1+1"),
    )


@pytest.fixture
def synchronisation_context(tmp_path, monkeypatch):
    """Create an isolated scientific workbook environment."""
    workbook_path = tmp_path / "scientific_registry.xlsx"

    workbook = Workbook()

    overview = workbook.active
    overview.title = "Project overview"
    overview.append(["Statistic", "Value"])
    overview.append(["Source verification", "Pending"])

    references = workbook.create_sheet("Scientific references")
    references.append(["id", "verification_status"])
    references.append(["REF-0001", "pending_review"])

    equations = workbook.create_sheet("Equation registry")
    equations.append(["id", "scientific_status"])
    equations.append(["EQ-D20-0001", "pending_review"])

    historical = workbook.create_sheet("Historical records")
    historical.append(["Historical identifier", "Value"])
    historical.append(["LEGACY-001", 100])
    historical.append(["Formula", "=1+1"])

    workbook.save(workbook_path)
    workbook.close()

    reference_records = [
        {
            "id": "REF-0001",
            "verification_status": "partially_reviewed",
            "verified_sections": [{"title": "Dry Matter"}],
        }
    ]

    equation_records = [
        {
            "id": "EQ-D20-0001",
            "scientific_status": "source_verified",
            "verification_evidence": [
                {
                    "review_id": "SV-D20-0001",
                    "reference_id": "REF-0001",
                }
            ],
        }
    ]

    def fake_load_records(filename, collection):
        if collection == "references":
            return reference_records

        if collection == "equations":
            return equation_records

        raise ValueError(f"Unexpected collection: {collection}")

    def fake_validation(*args, **kwargs):
        return subprocess.CompletedProcess(
            args=args,
            returncode=0,
        )

    monkeypatch.setattr(
        sync,
        "load_records",
        fake_load_records,
    )

    monkeypatch.setattr(
        sync.subprocess,
        "run",
        fake_validation,
    )

    monkeypatch.setattr(
        sync.Path,
        "home",
        staticmethod(lambda: tmp_path),
    )

    return workbook_path


def test_synchronisation_dry_run(
    synchronisation_context,
    capsys,
):
    path = synchronisation_context

    before = hashlib.sha256(path.read_bytes()).hexdigest()

    sync.synchronise(path, apply=False)

    after = hashlib.sha256(path.read_bytes()).hexdigest()

    assert before == after

    output = capsys.readouterr().out

    assert "DRY RUN" in output
    assert "Registry value verification: PASSED" in output
    assert "Worksheet preservation checks: PASSED" in output

    assert not (path.parent / "AnSciPy_Backups").exists()


def test_synchronisation_creates_backup(
    synchronisation_context,
):
    path = synchronisation_context

    original = path.read_bytes()

    sync.synchronise(path, apply=True)

    backup_directory = path.parent / "AnSciPy_Backups"

    backups = list(backup_directory.glob("*.xlsx"))

    assert len(backups) == 1
    assert backups[0].read_bytes() == original
    assert path.read_bytes() != original


def test_synchronisation_updates_reference_records(
    synchronisation_context,
):
    path = synchronisation_context

    sync.synchronise(path, apply=True)

    workbook = load_workbook(path)

    try:
        sheet = workbook["Scientific references"]

        headers = [cell.value for cell in sheet[1]]

        values = [cell.value for cell in sheet[2]]

        record = dict(zip(headers, values, strict=True))

        assert record["id"] == "REF-0001"

        assert record["verification_status"] == "partially_reviewed"

        assert json.loads(record["verified_sections"]) == [{"title": "Dry Matter"}]

    finally:
        workbook.close()


def test_synchronisation_updates_equation_records(
    synchronisation_context,
):
    path = synchronisation_context

    sync.synchronise(path, apply=True)

    workbook = load_workbook(path)

    try:
        sheet = workbook["Equation registry"]

        record = dict(
            zip(
                [cell.value for cell in sheet[1]],
                [cell.value for cell in sheet[2]],
                strict=True,
            )
        )

        assert record["id"] == "EQ-D20-0001"

        assert record["scientific_status"] == "source_verified"

        evidence = json.loads(record["verification_evidence"])

        assert evidence[0]["review_id"] == "SV-D20-0001"

    finally:
        workbook.close()


def test_synchronisation_preserves_historical_values(
    synchronisation_context,
):
    path = synchronisation_context

    workbook = load_workbook(path)

    original = sync.snapshot_worksheet(workbook["Historical records"])

    workbook.close()

    sync.synchronise(path, apply=True)

    workbook = load_workbook(path)

    try:
        updated = sync.snapshot_worksheet(workbook["Historical records"])

        assert updated == original

        assert workbook["Historical records"]["B3"].data_type == "f"

    finally:
        workbook.close()


def test_synchronisation_updates_overview(
    synchronisation_context,
):
    path = synchronisation_context

    sync.synchronise(path, apply=True)

    workbook = load_workbook(path)

    try:
        values = dict(
            workbook["Project overview"].iter_rows(
                min_row=2,
                max_col=2,
                values_only=True,
            )
        )

        assert values["Source-verified scientific equations"] == 1

        assert values["Equations not source verified"] == 0

        assert values["Source verification progress"] == 1.0

        assert values["Source verification"].startswith("1 of 1 equations")

    finally:
        workbook.close()


def test_synchronisation_rejects_failed_validation(
    synchronisation_context,
    monkeypatch,
):
    path = synchronisation_context

    original = path.read_bytes()

    def failed_validation(*args, **kwargs):
        raise subprocess.CalledProcessError(
            returncode=1,
            cmd="validate_registry.py",
        )

    monkeypatch.setattr(
        sync.subprocess,
        "run",
        failed_validation,
    )

    with pytest.raises(subprocess.CalledProcessError):
        sync.synchronise(path, apply=True)

    assert path.read_bytes() == original

    assert not (path.parent / "AnSciPy_Backups").exists()


def test_repeated_synchronisation_preserves_labels(
    synchronisation_context,
):
    path = synchronisation_context

    sync.synchronise(path, apply=True)
    sync.synchronise(path, apply=True)

    workbook = load_workbook(path)

    try:
        sheet = workbook["Project overview"]

        labels = [
            row[0]
            for row in sheet.iter_rows(
                min_row=2,
                values_only=True,
            )
        ]

        assert len(labels) == len(set(labels))

    finally:
        workbook.close()


def test_synchronisation_rejects_candidate_mismatch(
    synchronisation_context,
    monkeypatch,
):
    path = synchronisation_context

    original = path.read_bytes()

    def failed_verification(*args, **kwargs):
        raise ValueError("Synthetic verification failure")

    monkeypatch.setattr(
        sync,
        "verify_registry_sheet",
        failed_verification,
    )

    with pytest.raises(
        ValueError,
        match="Synthetic verification failure",
    ):
        sync.synchronise(path, apply=True)

    assert path.read_bytes() == original

    assert not (path.parent / "AnSciPy_Backups").exists()


def test_load_records_from_yaml(tmp_path, monkeypatch):
    monkeypatch.setattr(sync, "REGISTRY", tmp_path)

    records = [
        {
            "id": "REF-0001",
            "verification_status": "pending_review",
        }
    ]

    path = tmp_path / "references.yaml"

    path.write_text(
        yaml.safe_dump({"references": records}),
        encoding="utf-8",
    )

    assert (
        sync.load_records(
            "references.yaml",
            "references",
        )
        == records
    )


@pytest.mark.parametrize(
    "records",
    [
        None,
        [],
        {},
        "invalid",
        42,
        True,
    ],
)
def test_load_records_rejects_invalid_collection(
    tmp_path,
    monkeypatch,
    records,
):
    monkeypatch.setattr(sync, "REGISTRY", tmp_path)

    path = tmp_path / "references.yaml"

    path.write_text(
        yaml.safe_dump({"references": records}),
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match="Invalid registry collection",
    ):
        sync.load_records(
            "references.yaml",
            "references",
        )


def test_load_records_rejects_missing_file(
    tmp_path,
    monkeypatch,
):
    monkeypatch.setattr(sync, "REGISTRY", tmp_path)

    with pytest.raises(FileNotFoundError):
        sync.load_records(
            "missing.yaml",
            "references",
        )


def test_verify_registry_sheet_rejects_header_mismatch(
    worksheet,
):
    records = [
        {
            "id": "REF-0001",
            "title": "Original title",
        }
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    worksheet["B1"] = "incorrect_header"

    with pytest.raises(
        ValueError,
        match="Header mismatch",
    ):
        sync.verify_registry_sheet(
            worksheet,
            records,
            headers,
        )


def test_verify_registry_sheet_rejects_record_count(
    worksheet,
):
    records = [
        {
            "id": "REF-0001",
            "title": "Original title",
        }
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    worksheet.append(["REF-9999", "Unexpected record"])

    with pytest.raises(
        ValueError,
        match="Record count mismatch",
    ):
        sync.verify_registry_sheet(
            worksheet,
            records,
            headers,
        )


def test_verify_registry_sheet_accepts_empty_text(
    tmp_path,
    worksheet,
):
    records = [
        {
            "id": "REF-0001",
            "title": "",
        }
    ]

    headers = sync.update_registry_sheet(
        worksheet,
        records,
    )

    destination = tmp_path / "empty_text.xlsx"

    worksheet.parent.save(destination)

    workbook = load_workbook(destination)

    try:
        sync.verify_registry_sheet(
            workbook["Scientific references"],
            records,
            headers,
        )

    finally:
        workbook.close()


def test_synchronisation_rejects_changed_inventory(
    synchronisation_context,
    monkeypatch,
):
    path = synchronisation_context
    original = path.read_bytes()

    real_load_workbook = sync.load_workbook

    def modified_load_workbook(filename, *args, **kwargs):
        workbook = real_load_workbook(
            filename,
            *args,
            **kwargs,
        )

        if Path(filename).resolve() != path.resolve():
            workbook.create_sheet("Unexpected worksheet")

        return workbook

    monkeypatch.setattr(
        sync,
        "load_workbook",
        modified_load_workbook,
    )

    with pytest.raises(
        ValueError,
        match="Worksheet inventory changed",
    ):
        sync.synchronise(path, apply=True)

    assert path.read_bytes() == original


def test_synchronisation_rejects_changed_legacy_values(
    synchronisation_context,
    monkeypatch,
):
    path = synchronisation_context
    original = path.read_bytes()

    real_load_workbook = sync.load_workbook

    def modified_load_workbook(filename, *args, **kwargs):
        workbook = real_load_workbook(
            filename,
            *args,
            **kwargs,
        )

        if Path(filename).resolve() != path.resolve():
            workbook["Historical records"]["B2"] = 999

        return workbook

    monkeypatch.setattr(
        sync,
        "load_workbook",
        modified_load_workbook,
    )

    with pytest.raises(
        ValueError,
        match="Preserved worksheet changed",
    ):
        sync.synchronise(path, apply=True)

    assert path.read_bytes() == original


@pytest.mark.parametrize(
    ("arguments", "expected_apply"),
    [
        ([], False),
        (["--apply"], True),
    ],
)
def test_main_arguments(
    monkeypatch,
    arguments,
    expected_apply,
):
    calls = []

    def fake_synchronise(workbook_path, apply=False):
        calls.append((workbook_path, apply))

    monkeypatch.setattr(
        sync,
        "synchronise",
        fake_synchronise,
    )

    monkeypatch.setattr(
        sys,
        "argv",
        ["sync_scientific_workbook.py", *arguments],
    )

    sync.main()

    assert calls == [(sync.WORKBOOK, expected_apply)]


def test_script_entry_point(monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        ["sync_scientific_workbook.py", "--help"],
    )

    with pytest.raises(SystemExit) as error:
        runpy.run_path(
            str(SCRIPT),
            run_name="__main__",
        )

    assert error.value.code == 0

    output = capsys.readouterr().out

    assert "--apply" in output
