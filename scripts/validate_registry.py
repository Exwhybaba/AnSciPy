"""Validate AnSciPy scientific knowledge registries."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry"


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

    reference_ids = {record["id"] for record in references}
    equation_map = {record["id"]: record for record in equations}
    function_map = {record["id"]: record for record in functions}

    for reference in references:
        if not set(reference["domains"]) <= domain_ids:
            raise ValueError("Unknown reference domain.")

    for equation in equations:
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
        function_id = validation["function_id"]
        equation_id = validation["equation_id"]

        if function_id not in function_map:
            raise ValueError("Unknown validation function.")

        function = function_map[function_id]

        if equation_id not in function["equation_ids"]:
            raise ValueError("Validation equation mismatch.")

        domain = function["domain_id"]

        if not validation["id"].startswith(f"VAL-{domain}-"):
            raise ValueError("Validation domain identifier mismatch.")

        if not validation["cases"]:
            raise ValueError("Validation has no benchmark cases.")

        validate_unique(validation["cases"], "name")

        for case in validation["cases"]:
            if set(case["inputs"]) != set(function["parameters"]):
                raise ValueError("Benchmark parameter mismatch.")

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
