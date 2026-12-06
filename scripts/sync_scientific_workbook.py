"""Synchronise scientific verification records with the Excel registry."""

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry"

WORKBOOK = REGISTRY / "AnSciPy_Master_Scientific_Knowledge_Registry.xlsx"

SHEET_SOURCES = {
    "Scientific references": (
        "references.yaml",
        "references",
    ),
    "Equation registry": (
        "equations.yaml",
        "equations",
    ),
}


def load_records(filename, collection):
    """Load authoritative scientific records."""
    path = REGISTRY / filename

    with path.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)

    records = data[collection]

    if not isinstance(records, list) or not records:
        raise ValueError(f"Invalid registry collection: {collection}")

    return records


def serialise_value(value):
    """Convert nested scientific records to Excel-compatible values."""
    if isinstance(value, (dict, list)):
        return json.dumps(
            value,
            ensure_ascii=False,
            allow_nan=False,
        )

    return value


def write_value(cell, value):
    """Write registry values without interpreting text as formulas."""
    value = serialise_value(value)

    if isinstance(value, str) and len(value) > 32767:
        raise ValueError(f"Excel cell text limit exceeded: {cell.coordinate}")

    cell.value = value

    if isinstance(value, str):
        cell.data_type = "s"


def get_headers(sheet, records):
    """Preserve existing field order and append newly introduced fields."""
    headers = [cell.value for cell in sheet[1] if cell.value is not None]

    if len(headers) != len(set(headers)):
        raise ValueError(f"Duplicate headers in worksheet: {sheet.title}")

    for record in records:
        for field in record:
            if field not in headers:
                headers.append(field)

    return headers


def update_registry_sheet(sheet, records):
    """Replace a derived worksheet with authoritative registry records."""
    headers = get_headers(sheet, records)

    sheet.delete_rows(1, sheet.max_row)

    for column, header in enumerate(headers, start=1):
        cell = sheet.cell(row=1, column=column)
        write_value(cell, header)

        cell.font = Font(
            bold=True,
            color="FFFFFF",
        )

        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="17365D",
        )

        cell.alignment = Alignment(
            vertical="center",
            wrap_text=True,
        )

    for row_number, record in enumerate(records, start=2):
        for column, header in enumerate(headers, start=1):
            cell = sheet.cell(
                row=row_number,
                column=column,
            )

            write_value(cell, record.get(header))

            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True,
            )

    for column, header in enumerate(headers, start=1):
        letter = get_column_letter(column)

        sheet.column_dimensions[letter].width = min(
            max(len(header) + 4, 18),
            45,
        )

    sheet.freeze_panes = "B2"
    sheet.auto_filter.ref = sheet.dimensions

    return headers


def update_overview_value(sheet, label, value):
    """Update or append a project overview statistic."""
    matching_rows = [
        row for row in range(2, sheet.max_row + 1) if sheet.cell(row, 1).value == label
    ]

    if len(matching_rows) > 1:
        raise ValueError(f"Duplicate overview label: {label}")

    row = matching_rows[0] if matching_rows else sheet.max_row + 1

    write_value(sheet.cell(row, 1), label)
    write_value(sheet.cell(row, 2), value)


def update_overview(sheet, references, equations):
    """Update scientific verification progress."""
    reference_counts = Counter(record["verification_status"] for record in references)

    equation_counts = Counter(record["scientific_status"] for record in equations)

    verified = equation_counts["source_verified"]
    total_equations = len(equations)

    statistics = {
        "Snapshot": date.today().isoformat(),
        "Source verification": (
            f"{verified} of {total_equations} equations "
            "source verified. Independent scientific "
            "validation remains separate."
        ),
        "Source-verified scientific equations": verified,
        "Equations pending source verification": (equation_counts["pending_review"]),
        "Equations not source verified": (total_equations - verified),
        "Partially reviewed scientific references": (
            reference_counts["partially_reviewed"]
        ),
        "Scientific references pending review": (reference_counts["pending_review"]),
        "Fully reviewed scientific references": (reference_counts["reviewed"]),
        "Source verification progress": (verified / total_equations),
        "Independent validation": "Not established",
        "Expert review": "Pending",
    }

    for label, value in statistics.items():
        update_overview_value(sheet, label, value)

    for row in range(2, sheet.max_row + 1):
        if sheet.cell(row, 1).value == "Source verification progress":
            sheet.cell(row, 2).number_format = "0.0%"

    return reference_counts, equation_counts


def verify_registry_sheet(sheet, records, headers):
    """Verify worksheet values against authoritative records."""
    actual_headers = [cell.value for cell in sheet[1]]

    if actual_headers != headers:
        raise ValueError(f"Header mismatch: {sheet.title}")

    if sheet.max_row != len(records) + 1:
        raise ValueError(f"Record count mismatch: {sheet.title}")

    for row_number, record in enumerate(records, start=2):
        for column, header in enumerate(headers, start=1):
            expected = serialise_value(record.get(header))

            actual = sheet.cell(
                row=row_number,
                column=column,
            ).value

            if expected == "":
                expected = None

            if actual != expected:
                raise ValueError(
                    f"Value mismatch in {sheet.title}: row {row_number}, field {header}"
                )


def snapshot_worksheet(sheet):
    """Capture worksheet cell values for preservation checks."""
    return tuple(tuple(row) for row in sheet.iter_rows(values_only=True))


def synchronise(workbook_path, apply=False):
    """Prepare, verify and optionally save workbook updates."""
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "validate_registry.py"),
        ],
        cwd=ROOT,
        check=True,
    )

    workbook = load_workbook(
        workbook_path,
        data_only=False,
    )

    original_sheet_names = list(workbook.sheetnames)

    managed_sheets = {
        *SHEET_SOURCES,
        "Project overview",
    }

    preserved = {
        sheet.title: snapshot_worksheet(sheet)
        for sheet in workbook
        if sheet.title not in managed_sheets
    }

    loaded = {}
    headers_by_sheet = {}

    for sheet_name, source in SHEET_SOURCES.items():
        filename, collection = source

        records = load_records(filename, collection)
        loaded[sheet_name] = records

        headers_by_sheet[sheet_name] = update_registry_sheet(
            workbook[sheet_name],
            records,
        )

    reference_counts, equation_counts = update_overview(
        workbook["Project overview"],
        loaded["Scientific references"],
        loaded["Equation registry"],
    )

    with TemporaryDirectory(
        dir=workbook_path.parent,
        prefix="anscipy_workbook_",
    ) as temporary_directory:
        candidate = Path(temporary_directory) / workbook_path.name

        workbook.save(candidate)
        workbook.close()

        verified_workbook = load_workbook(
            candidate,
            data_only=False,
        )

        try:
            if verified_workbook.sheetnames != original_sheet_names:
                raise ValueError("Worksheet inventory changed.")

            for sheet_name, records in loaded.items():
                verify_registry_sheet(
                    verified_workbook[sheet_name],
                    records,
                    headers_by_sheet[sheet_name],
                )

            for sheet_name, original_values in preserved.items():
                actual_values = snapshot_worksheet(verified_workbook[sheet_name])

                if actual_values != original_values:
                    raise ValueError(f"Preserved worksheet changed: {sheet_name}")

        finally:
            verified_workbook.close()

        print("\nANSCIPY WORKBOOK SYNCHRONISATION")
        print("=" * 65)

        print("Worksheets:", len(original_sheet_names))
        print("Registry worksheets updated:", len(loaded))
        print("Overview worksheets updated: 1")
        print("Other worksheets preserved:", len(preserved))

        print("\nScientific reference statuses:")

        for status, count in sorted(reference_counts.items()):
            print(f"  {status}: {count}")

        print("\nScientific equation statuses:")

        for status, count in sorted(equation_counts.items()):
            print(f"  {status}: {count}")

        print("\nRegistry value verification: PASSED")
        print("Worksheet preservation checks: PASSED")

        if not apply:
            print("\nDRY RUN: Original workbook unchanged.")
            return

        backup_directory = Path.home() / "AnSciPy_Backups"
        backup_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

        backup = backup_directory / f"Scientific_Registry_{timestamp}.xlsx"

        shutil.copy2(workbook_path, backup)

        candidate.replace(workbook_path)

        print("\nBackup:", backup)
        print("Updated workbook:", workbook_path)
        print("Workbook synchronisation completed.")


def main():
    """Run workbook synchronisation from the command line."""
    parser = argparse.ArgumentParser(
        description=__doc__,
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Save the verified workbook updates.",
    )

    arguments = parser.parse_args()

    synchronise(
        WORKBOOK,
        apply=arguments.apply,
    )


if __name__ == "__main__":
    main()
