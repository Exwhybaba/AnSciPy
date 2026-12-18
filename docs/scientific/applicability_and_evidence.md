# Applicability and evidence in AnSciPy

The [generated equation matrix](equation_applicability_matrix.md) is rendered from `registry/equations.yaml` and `registry/references.yaml`. Do not edit the generated matrix by hand. After changing registry metadata, run:

```powershell
python scripts/generate_equation_applicability_matrix.py --write
python scripts/generate_equation_applicability_matrix.py --check
```

## Applicability classifications

- `shared_analytical_arithmetic` describes arithmetic applied to measured feed composition. It does not establish that a nutrient requirement, digestibility coefficient, or feeding recommendation applies to every species.
- `species_specific_nutritional_calculation` is reserved for calculations with a stated species-level nutritional basis.
- `model_specific` identifies an equation tied to a defined nutrition system. Its species list and production scope must remain bounded by that system.
- `method_restricted` identifies calculations whose meaning depends on a specified laboratory procedure or compatible analytical inputs.

An empty `applicable_species_ids` list means that this registry makes no species-specific nutritional claim. It does not mean the arithmetic is unusable for a species, and it does not certify feed-method suitability. Species records are only linked when an authoritative source establishes the intended biological scope.

## Evidence categories

Evidence statuses are independent. Source verification records whether the equation was checked against an authoritative source. Independent numerical validation requires independent reference calculations; synthetic expected values used to test implementation are not independent evidence. Laboratory validation, experimental validation, and expert review each require their own documented support.

Changing one status never changes another. For any non-pending status outside source verification, add a dated, category-specific evidence record and document before updating the status. Laboratory and experimental validation refer to different kinds of evidence and are not inferred from computational tests.

## Version and history

The equation registry retains `schema_version: "1.0"`; the matrix is an additive block versioned independently as `1.0.0`. This keeps existing consumers that ignore unknown YAML keys compatible. Matrix-aware consumers must check `applicability_evidence_matrix.schema_version`. The JSON Schema for each equation's matrix metadata is `registry/schemas/applicability-evidence-1.0.0.schema.json`.

`equation_version` tracks the versioned equation record. Each `change_history` entry records the version, date, and reason for a material metadata or scientific update. The initial matrix entry states that existing mathematical expressions and source evidence were preserved. A formula change requires a new reasoned history entry and should receive a version update; metadata status changes also require a history entry. `last_reviewed` is the date the current record was reviewed, not the source publication date.

The validator checks required fields, controlled statuses, source-status agreement, units against the equation definitions, registered species IDs, dated history, and evidence support for status promotion. It does not assess whether a scientific judgment is correct; scientific scope must be grounded in the linked source and review.
