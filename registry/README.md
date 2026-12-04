# AnSciPy Scientific Knowledge Registry

## Purpose

The scientific knowledge registry provides a structured, traceable foundation for the scientific methods, equations, models and computational functions implemented in AnSciPy.

## Registry Components

| File | Purpose |
|---|---|
| domains.yaml | Scientific knowledge domains |
| species.yaml | Animal taxonomic and applicability records |
| references.yaml | Scientific references |
| equations.yaml | Mathematical and scientific specifications |
| functions.yaml | Computational function specifications |
| validation.yaml | Scientific validation records |

The Excel master registry provides a complementary human-readable planning resource.

## Identifier Standards

- DXX: Scientific domain
- SP-XXXX: Animal taxon
- REF-XXXX: Scientific reference
- EQ-DXX-XXXX: Scientific equation
- FN-DXX-XXXX: Computational function
- VAL-DXX-XXXX: Validation record

Identifiers must remain stable and must not be reassigned to unrelated records.

## Scientific Integrity

Registry entries must distinguish verified scientific information from preliminary classifications, proposed equations and unvalidated implementations.

Every scientific equation must have a traceable reference or documented mathematical derivation.

Species applicability must be established for each species-dependent model.

## Validation

Run the following command from the project root:

`python scripts/validate_registry.py`

Structural registry validation does not establish scientific accuracy.

## Maintenance

Registry changes should undergo technical and scientific review.

Machine-readable YAML records will serve as the canonical structured registry once they have been reconciled with the Excel master registry.