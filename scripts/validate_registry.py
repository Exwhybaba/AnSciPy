"""Validate AnSciPy scientific knowledge registries."""

import re
from datetime import date
from math import isfinite
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry"

REFERENCE_VERIFICATION_STATUSES = frozenset(
    {
        "pending_review",
        "under_review",
        "partially_reviewed",
        "reviewed",
        "revision_required",
    }
)

EQUATION_SCIENTIFIC_STATUSES = frozenset(
    {
        "pending_review",
        "under_review",
        "source_verified",
        "revision_required",
        "unsupported",
    }
)

SCIENTIFIC_EVIDENCE_TYPES = frozenset(
    {
        "direct_equation",
        "mathematical_derivation",
    }
)

REVIEWED_REFERENCE_STATUSES = frozenset(
    {
        "partially_reviewed",
        "reviewed",
    }
)

VERIFICATION_EVIDENCE_FIELDS = frozenset(
    {
        "review_id",
        "reference_id",
        "review_date",
        "evidence_type",
        "source_locator",
        "review_document",
    }
)

MATRIX_SCHEMA_VERSION = "1.0.0"
MATRIX_EVIDENCE_STATUSES = {
    "source_verification": frozenset({"pending", "verified"}),
    "independent_numerical_validation": frozenset({"pending", "validated"}),
    "laboratory_validation": frozenset({"pending", "validated"}),
    "experimental_validation": frozenset({"pending", "validated"}),
    "expert_review": frozenset({"pending", "reviewed"}),
}
MATRIX_CLASSIFICATIONS = frozenset(
    {
        "shared_analytical_arithmetic",
        "species_specific_nutritional_calculation",
        "model_specific",
        "method_restricted",
    }
)
MATRIX_FIELDS = frozenset(
    {
        "equation_version",
        "classification",
        "applicable_species_ids",
        "production_scope",
        "material_scope",
        "analytical_method",
        "nutritional_basis",
        "units",
        "evidence_status",
        "evidence_support",
        "limitations",
        "last_reviewed",
        "change_history",
    }
)


def load_registry(filename):
    """Load a YAML registry file."""
    path = REGISTRY / filename

    with path.open(encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ValueError(f"Invalid registry: {filename}")

    if data.get("project") != "AnSciPy":
        raise ValueError(f"Invalid project name: {filename}")

    if data.get("schema_version") != "1.0":
        raise ValueError(f"Unsupported schema: {filename}")

    return data


def validate_unique(records, field):
    """Ensure that a registry field contains unique values."""
    values = [record[field] for record in records]

    if len(values) != len(set(values)):
        raise ValueError(f"Duplicate values in field: {field}")


def is_finite_number(value):
    """Return whether a value is a finite real numerical scalar."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False

    try:
        return isfinite(value)
    except (OverflowError, ValueError):
        return False


def validate_status(record, field, allowed_statuses):
    """Validate a controlled scientific status field."""
    status = record.get(field)

    if not isinstance(status, str) or status not in allowed_statuses:
        raise ValueError(f"Invalid {field} for {record['id']}: {status!r}")

    return status


def validate_verification_evidence(
    equation,
    references_by_id,
    project_root,
):
    """Validate evidence supporting source-verified equations."""
    if equation["scientific_status"] != "source_verified":
        return

    equation_id = equation["id"]

    evidence_records = equation.get("verification_evidence")

    if not isinstance(evidence_records, list) or not evidence_records:
        raise ValueError(f"Missing verification evidence for {equation_id}.")

    review_directory = (
        project_root / "research" / "validation" / "equation_reviews"
    ).resolve()

    seen = set()

    for evidence in evidence_records:
        if not isinstance(evidence, dict):
            raise ValueError(f"Invalid evidence record for {equation_id}.")

        missing = VERIFICATION_EVIDENCE_FIELDS - evidence.keys()

        if missing:
            raise ValueError(
                f"Missing evidence fields for {equation_id}: {sorted(missing)}"
            )

        for field in sorted(VERIFICATION_EVIDENCE_FIELDS):
            value = evidence[field]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Invalid evidence field {field} for {equation_id}.")

        review_id = evidence["review_id"]
        reference_id = evidence["reference_id"]
        review_date = evidence["review_date"]
        evidence_type = evidence["evidence_type"]

        if not re.fullmatch(r"SV-D\d{2}-\d{4}", review_id):
            raise ValueError(f"Invalid review identifier for {equation_id}.")

        expected_prefix = f"SV-{equation['domain_id']}-"

        if not review_id.startswith(expected_prefix):
            raise ValueError(f"Review domain mismatch for {equation_id}.")

        if reference_id not in references_by_id:
            raise ValueError(f"Unknown evidence reference for {equation_id}.")

        if reference_id not in equation["reference_ids"]:
            raise ValueError(f"Unassociated evidence reference for {equation_id}.")

        reference = references_by_id[reference_id]

        if reference["verification_status"] not in REVIEWED_REFERENCE_STATUSES:
            raise ValueError(
                f"Evidence reference has not been reviewed for {equation_id}."
            )

        try:
            parsed_date = date.fromisoformat(review_date)
        except ValueError as exc:
            raise ValueError(f"Invalid review date for {equation_id}.") from exc

        if parsed_date.isoformat() != review_date:
            raise ValueError(f"Noncanonical review date for {equation_id}.")

        if evidence_type not in SCIENTIFIC_EVIDENCE_TYPES:
            raise ValueError(f"Invalid evidence type for {equation_id}.")

        relative_path = Path(evidence["review_document"])

        if relative_path.is_absolute():
            raise ValueError(f"Absolute review document path for {equation_id}.")

        document = (project_root / relative_path).resolve()

        if not document.is_relative_to(review_directory):
            raise ValueError(f"Invalid review document location for {equation_id}.")

        if document.suffix.lower() != ".md":
            raise ValueError(f"Invalid review document format for {equation_id}.")

        if not document.is_file():
            raise ValueError(f"Missing review document for {equation_id}.")

        evidence_key = (
            review_id,
            reference_id,
            evidence_type,
            evidence["source_locator"],
            document,
        )

        if evidence_key in seen:
            raise ValueError(f"Duplicate verification evidence for {equation_id}.")

        seen.add(evidence_key)

        content = document.read_text(encoding="utf-8")

        for identifier in (equation_id, reference_id, review_id):
            if identifier not in content:
                raise ValueError(
                    f"Review document missing {identifier} for {equation_id}."
                )


def validate_applicability_matrix(equation, species_ids, matrix_version):
    """Validate versioned applicability and evidence metadata."""
    equation_id = equation["id"]
    metadata = equation.get("applicability_evidence")

    if not isinstance(metadata, dict):
        raise ValueError(
            f"Missing applicability/evidence matrix record for {equation_id}."
        )

    missing = MATRIX_FIELDS - metadata.keys()

    if missing:
        raise ValueError(
            "Missing applicability/evidence fields for "
            f"{equation_id}: {sorted(missing)}"
        )

    if matrix_version != MATRIX_SCHEMA_VERSION:
        raise ValueError(f"Unsupported applicability matrix schema: {matrix_version!r}")

    version = metadata["equation_version"]

    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"Invalid equation version for {equation_id}.")

    if (
        not isinstance(metadata["classification"], str)
        or metadata["classification"] not in MATRIX_CLASSIFICATIONS
    ):
        raise ValueError(f"Invalid applicability classification for {equation_id}.")

    taxa = metadata["applicable_species_ids"]

    if (
        not isinstance(taxa, list)
        or not all(isinstance(item, str) for item in taxa)
        or len(taxa) != len(set(taxa))
    ):
        raise ValueError(f"Invalid applicable species list for {equation_id}.")

    if not set(taxa) <= species_ids:
        raise ValueError(f"Unknown applicable species for {equation_id}.")

    for field in (
        "production_scope",
        "material_scope",
        "analytical_method",
        "nutritional_basis",
    ):
        if not isinstance(metadata[field], str) or not metadata[field].strip():
            raise ValueError(f"Invalid {field} for {equation_id}.")

    units = metadata["units"]

    if not isinstance(units, dict) or set(units) != {"inputs", "output"}:
        raise ValueError(f"Invalid units mapping for {equation_id}.")

    expected_units = {
        "inputs": {item["name"]: item["unit"] for item in equation["inputs"]},
        "output": equation["output"]["unit"],
    }

    if units != expected_units:
        raise ValueError(
            f"Matrix units disagree with equation definitions for {equation_id}."
        )

    statuses = metadata["evidence_status"]

    if not isinstance(statuses, dict) or set(statuses) != set(MATRIX_EVIDENCE_STATUSES):
        raise ValueError(f"Invalid evidence categories for {equation_id}.")

    for category, allowed in MATRIX_EVIDENCE_STATUSES.items():
        status = statuses[category]

        if not isinstance(status, str) or status not in allowed:
            raise ValueError(f"Invalid {category} status for {equation_id}: {status!r}")

    support = metadata["evidence_support"]
    support_categories = set(MATRIX_EVIDENCE_STATUSES) - {"source_verification"}

    if not isinstance(support, dict) or set(support) != support_categories:
        raise ValueError(f"Invalid evidence support mapping for {equation_id}.")

    for category in support_categories:
        records = support[category]

        if not isinstance(records, list):
            raise ValueError(f"Invalid evidence records for {equation_id}: {category}.")

        if statuses[category] != "pending" and not records:
            raise ValueError(
                f"{category} cannot be promoted without supporting evidence "
                f"for {equation_id}."
            )

        for record in records:
            required = {"evidence_id", "date", "description", "document"}

            if not isinstance(record, dict) or not required <= record.keys():
                raise ValueError(f"Incomplete {category} evidence for {equation_id}.")

            if any(
                not isinstance(record[field], str) or not record[field].strip()
                for field in required
            ):
                raise ValueError(
                    f"Invalid {category} evidence fields for {equation_id}."
                )

            try:
                evidence_date = date.fromisoformat(record["date"])
            except ValueError as exc:
                raise ValueError(
                    f"Invalid {category} evidence date for {equation_id}."
                ) from exc

            if evidence_date.isoformat() != record["date"]:
                raise ValueError(
                    f"Noncanonical {category} evidence date for {equation_id}."
                )

            document = Path(record["document"])

            if (
                document.is_absolute()
                or ".." in document.parts
                or document.suffix.lower() != ".md"
                or not document.as_posix().startswith("research/validation/")
            ):
                raise ValueError(
                    f"Invalid {category} evidence document for {equation_id}."
                )

            if not (REGISTRY.parent / document).is_file():
                raise ValueError(
                    f"Missing {category} evidence document for {equation_id}."
                )

    limitations = metadata["limitations"]

    if not isinstance(limitations, list) or not all(
        isinstance(item, str) and item.strip() for item in limitations
    ):
        raise ValueError(f"Invalid matrix limitations for {equation_id}.")

    expected_source_status = (
        "verified" if equation["scientific_status"] == "source_verified" else "pending"
    )

    if statuses["source_verification"] != expected_source_status:
        raise ValueError(f"Source evidence status mismatch for {equation_id}.")

    history = metadata["change_history"]

    if not isinstance(history, list) or not history:
        raise ValueError(f"Missing applicability change history for {equation_id}.")

    for entry in history:
        if (
            not isinstance(entry, dict)
            or not {"version", "date", "reason"} <= entry.keys()
        ):
            raise ValueError(f"Invalid change history entry for {equation_id}.")

        if not isinstance(entry["reason"], str) or not entry["reason"].strip():
            raise ValueError(f"Invalid change history reason for {equation_id}.")

        if not re.fullmatch(r"\d+\.\d+\.\d+", str(entry["version"])):
            raise ValueError(f"Invalid history version for {equation_id}.")

        try:
            parsed = date.fromisoformat(entry["date"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid history date for {equation_id}.") from exc

        if parsed.isoformat() != entry["date"]:
            raise ValueError(f"Noncanonical history date for {equation_id}.")

    if history[-1]["version"] != version:
        raise ValueError(f"Latest history version mismatch for {equation_id}.")

    reviewed = metadata["last_reviewed"]

    try:
        parsed_reviewed = date.fromisoformat(reviewed)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Invalid last reviewed date for {equation_id}.") from exc

    if parsed_reviewed.isoformat() != reviewed or reviewed != history[-1]["date"]:
        raise ValueError(f"Last reviewed date mismatch for {equation_id}.")


def validate_domains():
    """Validate scientific domain records."""
    data = load_registry("domains.yaml")
    domains = data["domains"]

    if len(domains) != 30:
        raise ValueError("Expected 30 scientific domains.")

    validate_unique(domains, "id")
    validate_unique(domains, "module")

    expected = {f"D{i:02d}" for i in range(1, 31)}
    actual = {domain["id"] for domain in domains}

    if actual != expected:
        raise ValueError("Unexpected domain identifiers.")

    for domain in domains:
        if not domain["name"].strip():
            raise ValueError("Domain name cannot be empty.")

        if not domain["module"].isidentifier():
            raise ValueError("Invalid Python module name.")

    return len(domains)


def validate_species():
    """Validate animal species registry records."""
    data = load_registry("species.yaml")
    species = data["species"]

    if not isinstance(species, list) or not species:
        raise ValueError("Species registry cannot be empty.")

    validate_unique(species, "id")
    validate_unique(species, "scientific_name")

    required_fields = {
        "id",
        "common_name",
        "scientific_name",
        "taxonomic_class",
        "digestive_group",
        "tags",
    }

    allowed_groups = {
        "ruminant",
        "monogastric",
        "hindgut_fermenter",
        "camelid_foregut_fermenter",
        "avian",
        "fish",
        "crustacean",
        "insect",
    }

    for record in species:
        missing = required_fields - record.keys()

        if missing:
            raise ValueError(f"Missing species fields: {sorted(missing)}")

        if not re.fullmatch(r"SP-\d{4}", record["id"]):
            raise ValueError("Invalid species identifier.")

        for field in required_fields - {"tags"}:
            value = record[field]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Invalid species field: {field}")

        if record["digestive_group"] not in allowed_groups:
            raise ValueError("Unknown digestive group.")

        tags = record["tags"]

        if not isinstance(tags, list) or not tags:
            raise ValueError("Species must have classification tags.")

        if not all(isinstance(tag, str) and tag.strip() for tag in tags):
            raise ValueError("Invalid species classification tag.")

    return len(species)


def validate_scientific_records():
    """Validate scientific registry identifiers and relationships."""
    domains = load_registry("domains.yaml")["domains"]
    references = load_registry("references.yaml")["references"]
    equations = load_registry("equations.yaml")["equations"]
    functions = load_registry("functions.yaml")["functions"]
    validations = load_registry("validation.yaml")["validations"]
    equation_registry = load_registry("equations.yaml")
    matrix_header = equation_registry.get("applicability_evidence_matrix")
    if not isinstance(matrix_header, dict):
        raise ValueError("Missing applicability/evidence matrix schema declaration.")

    matrix_version = matrix_header.get("schema_version")
    last_updated = matrix_header.get("last_updated")
    try:
        matrix_date = date.fromisoformat(last_updated)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid applicability/evidence matrix update date.") from exc

    if matrix_date.isoformat() != last_updated:
        raise ValueError("Noncanonical applicability/evidence matrix update date.")

    for field in ("description", "promotion_rule"):
        if (
            not isinstance(matrix_header.get(field), str)
            or not matrix_header[field].strip()
        ):
            raise ValueError(f"Invalid applicability/evidence matrix {field}.")

    declared_statuses = matrix_header.get("evidence_status_definitions")
    expected_declared_statuses = {
        category: sorted(statuses)
        for category, statuses in MATRIX_EVIDENCE_STATUSES.items()
    }
    if declared_statuses != expected_declared_statuses:
        raise ValueError("Matrix evidence status definitions disagree with validator.")
    species = load_registry("species.yaml")["species"]
    species_ids = {record["id"] for record in species}

    domain_ids = {record["id"] for record in domains}

    collections = [
        (references, r"REF-\d{4}"),
        (equations, r"EQ-D\d{2}-\d{4}"),
        (functions, r"FN-D\d{2}-\d{4}"),
        (validations, r"VAL-D\d{2}-\d{4}"),
    ]

    for records, pattern in collections:
        validate_unique(records, "id")

        for record in records:
            if not re.fullmatch(pattern, record["id"]):
                raise ValueError(f"Invalid identifier: {record['id']}")

    references_by_id = {record["id"]: record for record in references}

    reference_ids = set(references_by_id)

    equation_map = {record["id"]: record for record in equations}

    function_map = {record["id"]: record for record in functions}

    for reference in references:
        validate_status(
            reference,
            "verification_status",
            REFERENCE_VERIFICATION_STATUSES,
        )

        if not set(reference["domains"]) <= domain_ids:
            raise ValueError("Unknown reference domain.")

    for equation in equations:
        validate_status(
            equation,
            "scientific_status",
            EQUATION_SCIENTIFIC_STATUSES,
        )

        domain = equation["domain_id"]

        if domain not in domain_ids:
            raise ValueError("Unknown equation domain.")

        if not equation["id"].startswith(f"EQ-{domain}-"):
            raise ValueError("Equation domain identifier mismatch.")

        if not equation["reference_ids"]:
            raise ValueError("Equation has no scientific reference.")

        if not set(equation["reference_ids"]) <= reference_ids:
            raise ValueError("Unknown equation reference.")

        if not equation["expression"].strip():
            raise ValueError("Equation expression is empty.")

        validate_applicability_matrix(equation, species_ids, matrix_version)

        validate_verification_evidence(
            equation,
            references_by_id,
            REGISTRY.parent,
        )

    for function in functions:
        domain = function["domain_id"]

        if domain not in domain_ids:
            raise ValueError("Unknown function domain.")

        if not function["id"].startswith(f"FN-{domain}-"):
            raise ValueError("Function domain identifier mismatch.")

        if not function["name"].isidentifier():
            raise ValueError("Invalid function name.")

        if not function["equation_ids"]:
            raise ValueError("Function has no scientific equation.")

        for equation_id in function["equation_ids"]:
            if equation_id not in equation_map:
                raise ValueError("Unknown function equation.")

            if equation_map[equation_id]["domain_id"] != domain:
                raise ValueError("Function equation domain mismatch.")

    for validation in validations:
        tolerance = validation.get("absolute_tolerance")

        if not is_finite_number(tolerance) or tolerance < 0:
            raise ValueError(
                "Benchmark absolute tolerance must be a finite non-negative number."
            )

        function_id = validation["function_id"]

        if function_id not in function_map:
            raise ValueError("Unknown validation function.")

        function = function_map[function_id]

        has_single_equation = "equation_id" in validation
        has_multiple_equations = "equation_ids" in validation

        if has_single_equation == has_multiple_equations:
            raise ValueError(
                "Validation must define either equation_id "
                "or equation_ids, but not both."
            )

        if has_single_equation:
            equation_ids = [validation["equation_id"]]
        else:
            equation_ids = validation["equation_ids"]

        if not isinstance(equation_ids, list) or not equation_ids:
            raise ValueError("Validation has no scientific equations.")

        if not all(isinstance(item, str) for item in equation_ids):
            raise ValueError("Invalid validation equation identifier.")

        if len(equation_ids) != len(set(equation_ids)):
            raise ValueError("Duplicate validation equation identifiers.")

        validation_equations = set(equation_ids)
        function_equations = set(function["equation_ids"])

        if not validation_equations <= function_equations:
            raise ValueError("Validation equation mismatch.")

        if function["return_type"] == "ProximateComposition":
            if validation_equations != function_equations:
                raise ValueError(
                    "Structured validation must cover all function equations."
                )

        domain = function["domain_id"]

        if not validation["id"].startswith(f"VAL-{domain}-"):
            raise ValueError("Validation domain identifier mismatch.")

        if not validation["cases"]:
            raise ValueError("Validation has no benchmark cases.")

        validate_unique(validation["cases"], "name")

        for case in validation["cases"]:
            if set(case["inputs"]) != set(function["parameters"]):
                raise ValueError("Benchmark parameter mismatch.")

            expected = case["expected"]
            return_type = function["return_type"]

            if return_type == "ProximateComposition":
                return_fields = function.get("return_fields")

                if not isinstance(return_fields, dict) or not return_fields:
                    raise ValueError("Structured function must define return fields.")

                if not isinstance(expected, dict):
                    raise ValueError("Structured benchmark must contain a dictionary.")

                if set(expected) != set(return_fields):
                    raise ValueError("Structured benchmark return fields mismatch.")

                for field, unit in return_fields.items():
                    value = expected[field]

                    if unit == "percent":
                        if not is_finite_number(value) or not 0 <= value <= 100:
                            raise ValueError(
                                f"Invalid percentage benchmark field: {field}"
                            )

                    elif unit == "categorical":
                        if value not in ("as_fed", "dry_matter"):
                            raise ValueError(f"Invalid reporting basis: {field}")

                    else:
                        raise ValueError(f"Unsupported structured field unit: {unit}")

            elif return_type == "float":
                if not is_finite_number(expected):
                    raise ValueError(
                        "Scalar benchmark must contain a finite numerical value."
                    )

            else:
                raise ValueError(f"Unsupported function return type: {return_type}")

    return {
        "references": len(references),
        "equations": len(equations),
        "functions": len(functions),
        "validations": len(validations),
        "benchmark_cases": sum(len(record["cases"]) for record in validations),
    }


def main():
    """Validate all configured scientific registries."""
    domain_count = validate_domains()
    species_count = validate_species()
    counts = validate_scientific_records()

    print("AnSciPy Scientific Registry")
    print("-" * 40)
    print(f"Scientific domains: {domain_count}")
    print(f"Animal taxa: {species_count}")
    print(f"Scientific references: {counts['references']}")
    print(f"Scientific equations: {counts['equations']}")
    print(f"Function specifications: {counts['functions']}")
    print(f"Validation records: {counts['validations']}")
    print(f"Benchmark cases: {counts['benchmark_cases']}")
    print("-" * 40)
    print("All configured registry checks passed.")


if __name__ == "__main__":
    main()
