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


def main():
    """Validate the available scientific registries."""
    domain_count = validate_domains()
    species_count = validate_species()

    print("AnSciPy Scientific Registry")
    print("-" * 35)
    print(f"Scientific domains: {domain_count}")
    print(f"Animal taxa: {species_count}")
    print("Domain registry validation passed.")
    print("Species registry validation passed.")
    print("-" * 35)
    print("All configured registry checks passed.")


if __name__ == "__main__":
    main()
