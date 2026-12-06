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


### Scientific Verification Status

AnSciPy distinguishes between scientific source verification,
computational implementation and independent scientific
validation.

Reference and equation verification statuses describe the
extent to which original scientific publications have been
examined.

Candidate reference sections and equation locators must not
be interpreted as independently confirmed source locations.

Passing analytical benchmarks establishes agreement with
specified mathematical expectations. It does not establish
the accuracy of laboratory measurements, methodological
suitability or biological predictions.

Synthetic benchmark data must be explicitly distinguished
from published measurements and independent experimental data.

Independent scientific validation and expert review must
be documented separately.

#### Scientific Reference Statuses

| Status | Meaning |
|---|---|
| pending_review | Original-source examination has not been completed. |
| under_review | Scientific source examination is in progress. |
| partially_reviewed | Selected sections or methods have undergone review. |
| reviewed | The defined reference review scope has been completed. |
| revision_required | Identified issues require corrective action. |

#### Scientific Equation Statuses

| Status | Meaning |
|---|---|
| pending_review | Original-source equation verification remains outstanding. |
| under_review | Scientific equation examination is in progress. |
| source_verified | Mathematical agreement with the original source has been documented. |
| revision_required | Scientific or computational discrepancies require correction. |
| unsupported | Available scientific evidence does not support the equation specification. |

#### Scientific Verification Evidence

Every equation classified as `source_verified` must have supporting verification evidence.

The required evidence fields are:

| Field | Purpose |
|---|---|
| review_id | Unique scientific review identifier |
| reference_id | Associated scientific reference |
| review_date | Review date in ISO 8601 calendar format |
| evidence_type | Direct equation or mathematical derivation |
| source_locator | Location within the original scientific publication |
| review_document | Relative path to the supporting scientific review document |

The scientific registry validator checks the presence, structure and configured relationships of verification evidence.

Structural validation establishes traceability but does not independently establish the scientific accuracy of the supporting evidence.

Scientific review documents are maintained in `research/validation/equation_reviews/`.

The authoritative scientific records remain the YAML registries. The Excel workbook provides a complementary human-readable representation.

## Validation

Run the following command from the project root:

`python scripts/validate_registry.py`

Structural registry validation does not establish scientific accuracy.

## Maintenance

Registry changes should undergo technical and scientific review.

The machine-readable YAML files are the authoritative
structured scientific registry.

The Excel master registry serves as a complementary
human-readable research, planning and reporting resource.

Any discrepancies between the two systems must be
investigated and reconciled through documented review.

### Workbook synchronisation

From a repository checkout containing the master workbook, install development dependencies and validate the registries:

```bash
python -m pip install -e ".[dev]"
python scripts/validate_registry.py
python scripts/sync_scientific_workbook.py
```

The last command performs a dry run. Close the workbook in Excel before applying changes:

```bash
python scripts/sync_scientific_workbook.py --apply
```

The utility updates the Scientific references and Equation registry worksheets and Project overview verification statistics. It verifies the candidate workbook, checks other worksheet cell values and creates a backup before replacement. These checks do not guarantee preservation of every Excel formatting or drawing property. Other YAML collections require separate workbook reconciliation. Historical worksheets are not authoritative records. The workbook is not included in the source distribution.
