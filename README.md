
# AnSciPy

**Animal Science Python**

*Open-source scientific computing for Animal Science.*

## Overview

AnSciPy is an open-source Python library designed to provide scientifically grounded computational tools for Animal Science, agricultural research and livestock production.

The project aims to bridge the gap between established animal science knowledge and modern scientific computing by translating scientific equations, mathematical models, analytical methods and research techniques into accessible, reusable Python functions.

## Vision

To become a comprehensive, reliable and accessible scientific computing ecosystem for Animal Science worldwide.

## Mission

To develop transparent, reproducible and scientifically traceable computational tools for animal scientists, researchers, students, educators and industry professionals.

## Scientific Scope

AnSciPy aims to support:

- Animal nutrition and feed science
- Agricultural biochemistry and metabolism
- Animal genetics and breeding
- Animal physiology and reproduction
- Animal growth and development
- Animal production and management
- Animal health and welfare
- Animal products and processing
- Pasture and forage science
- Environmental sustainability
- Biostatistics and experimental research
- Precision animal science

## Scientific Principles

The project is guided by the following principles:

- Scientific accuracy
- Transparent methodologies
- Traceable scientific references
- Reproducibility
- Species-specific applicability
- Standardised measurement units
- Open-source collaboration
- Continuous scientific validation

## Development Status

AnSciPy is currently in the pre-alpha development stage
(version `0.1.0.dev0`).

The scientific knowledge framework, foundational computing
infrastructure and initial feed chemistry modules have
been established and remain under active development.

Current development focuses on equation applicability and evidence
documentation, expansion of computational capabilities and preparation
for the first public release.

### Current Development Milestones

| Metric | Current status |
|---|---:|
| Registered scientific domains | 30 |
| Registered animal taxa | 25 |
| Registered scientific references | 12 |
| Registered scientific equations | 26 |
| Source-verified scientific equations | 26 |
| Equations pending source verification | 0 |
| Original-source verification progress | 100% |
| Partially reviewed scientific references | 7 |
| Scientific references pending review | 5 |
| Fully reviewed scientific references | 0 |
| Implemented feed science functions | 25 |
| Registered validation records | 27 |
| Synthetic analytical benchmarks | 120 |
| Passing regression tests (latest full local run) | 1,810 |
| Passing documentation tests (latest full local run) | 31 |
| Statement coverage (latest full local run) | 99% |
| Branch coverage (latest full local run) | 99% |

The latest full regression and coverage run was recorded on
19 December 2026 using Python 3.11.9 on Windows. It ran from
the working tree and included the calcimeter carbonate calculation and
registry benchmark integration. It completed with 1,810 passing tests and
99% statement and branch coverage.

Coverage includes the AnSciPy package, scientific registry
validator, applicability matrix generator and workbook
synchronisation script.

Subsequent crude protein scientific verification on
6 December 2026 confirmed:

- 38 dedicated crude protein tests passed.
- 114 registered analytical benchmark tests passed.
- 29 documentation tests passed.
- Scientific registry validation passed.
- Scientific evidence audit passed.
- Ruff linting and formatting checks passed.
- Master scientific workbook reconciliation passed.
- Python computational structure remained unchanged.

The complete regression suite was not rerun during
the crude protein documentation-focused milestone.

Original-source examination of the 24 feed equations is complete. The
calcium digest mass-balance relationship was cross-checked against ISO
27085:2009, and the calcimeter carbonate-equivalent equation was checked
against EU Regulation 2025/782 Part P on 19 December 2026. The former ISO
edition is withdrawn and supports arithmetic only. Independent numerical,
laboratory, experimental and expert validation remain outstanding.

The 24 source-verified equations have undergone documented
original-source examination.

Six scientific references have been partially reviewed,
while five references remain pending review. REF-0011 records the limited
ISO 27085:2009 clause 10.4 cross-check; REF-0010 records ISO 6490-1 as method
context, with its full calculation section still pending review.

Carbohydrate estimates and nutrient basis conversions
were examined under SV-D20-0004 on 17 December 2026.
The NFE calculation, total carbohydrate estimate and
dry matter basis conversions are documented in the
scientific review. Detergent fibre calculations and
difference relationships were examined under SV-D20-0005.
The composition residual in NRC Equation 2-4a was examined
under SV-D20-0006. It is distinct from NRC's truly digestible
NFC estimate, which additionally applies a digestibility factor
and processing adjustment factor.

### Implemented Scientific Capabilities

- Scientific units and measurement conversions.
- Scientific constants and numerical validation.
- Dry matter and moisture analysis.
- Crude protein estimation.
- Ash and organic matter analysis.
- Ether extract and crude fibre analysis.
- Nitrogen-free extract estimation.
- Total carbohydrate estimation by difference.
- Nutrient reporting basis conversions.
- Feed mass and dry matter mass conversions.
- Detergent fibre analysis.
- Hemicellulose and cellulose estimation.
- Protein-corrected non-fibre carbohydrate estimation.
- Integrated proximate composition analysis.
- Immutable structured feed composition results.
- Proximate composition mass balance verification.
- Integrated as-fed and dry matter basis conversions.
- Scientific registry integrity validation.
- Structured analytical benchmark verification.
- Experimental post-measurement calcium digest calculation and QC specification
  assessment pilot; not a laboratory method or routine QC reporting system.

### Scientific Readiness

Documented original-source reviews cover the 24 feed equations currently
marked `source_verified`. The calcium digest mass-balance relationship has
also been cross-checked against ISO 27085:2009 clause 10.4. ISO lists this
edition as withdrawn; its high-mineral-content scope note cautions that more
precise methods are available above 5% mineral content. This verifies only
the arithmetic relationship, not method suitability for limestone or
compliance with the standard.
The review records and per-equation evidence are linked from the
[applicability and evidence matrix](docs/scientific/equation_applicability_matrix.md).
The current reviews cover FAO feed-analysis methods, nutrient basis
conversions and the NRC dairy-cattle energy chapter. Each equation's
method, scope and limitations remain visible in the registry and review
documents.

Source verification records agreement between the implementation and a
cited source under stated assumptions. It is separate from independent
numerical validation, laboratory or experimental validation, and expert
review. The registered benchmark cases are synthetic; they do not establish
biological validity or performance on independent measurements. Those
additional evidence categories remain pending.

AnSciPy remains pre-alpha. The current evidence does not establish
production readiness, laboratory method suitability, or fitness for
professional scientific decision-making.

### Laboratory Calculation and QC Pilot

AnSciPy includes an experimental calculation for converting an already
measured elemental calcium digest concentration into a sample mass fraction,
plus a basic assessment against limits supplied by the user. See the
[laboratory/QC roadmap and worked example](docs/laboratory_qc_roadmap.md).
The calculation does not perform sample digestion, instrument calibration or
the calcium assay. It does not infer calcium carbonate content, prescribe
limits, or establish that a method is suitable for a particular limestone or
feed matrix. ISO 27085:2009 is a historical arithmetic cross-check only: ISO
lists it as withdrawn, and the standard itself notes that more precise
techniques are available for products above 5% mineral content. Laboratories
must use a current controlled analytical method, validated preparation and
reporting basis. The package also provides
`carbonate_equivalent_from_calcimeter(sample_co2_ml, reference_co2_ml,
sample_mass_g)` for the calculation in EU Regulation 2025/782 Part P. It
reports feed carbonates as CaCO3 equivalent, not elemental calcium. Part P
excludes samples containing iron carbonate, and its regulatory applicability
depends on jurisdiction. The function does not perform the calcimeter assay.

The specification assessment only applies the explicit comparison rule
selected by its caller. The example limits in the roadmap are illustrative.
This pilot has software tests but no independent laboratory validation or
expert review, and is not intended as standalone authorization for routine
quality-control decisions. ISO 6490-1:1985 is listed by ISO as current after
review; the separate ISO 6490-2:1983 AAS standard is withdrawn. These method
references do not validate AnSciPy's implementation.

An additive total-phosphorus calculation utility is documented in
[`docs/laboratory_phosphorus.md`](docs/laboratory_phosphorus.md). It calculates
elemental P from a calibration-derived digest concentration using the routine
EU photometric method's solution-volume basis. It does not perform the assay
or infer available phosphorus.

## Founder

Oyelayo Seye Daniel

Animal Science | Agricultural Biochemistry and Nutrition | Scientific Computing

## Contributing

Contributions from animal scientists, researchers, educators and software
developers are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Scientific contributions should
include traceable references, equations, units, assumptions, applicability,
limitations and appropriate tests.

## Installation

Python 3.11 or later is required. From the local project root, install
AnSciPy in editable mode:

```powershell
python -m pip install -e .
```

For development and testing:

```powershell
python -m pip install -e ".[dev]"
```

The project is in pre-alpha development. Public PyPI availability has
not been confirmed.

## Quick Start

AnSciPy currently provides foundational scientific computing
utilities and initial feed chemistry analysis functions.

### Feed Chemistry

```python
from anscipy.feeds import (
    dry_matter,
    moisture_content,
    dry_matter_from_dish,
)

# Calculate dry matter percentage.
dm = dry_matter(100, 88)
print(dm)  # 88.0

# Calculate apparent moisture percentage.
moisture = moisture_content(dm)
print(moisture)  # 12.0

# Calculate dry matter from laboratory measurements.
dm_lab = dry_matter_from_dish(
    dish_mass=30,
    dish_original_mass=35,
    dish_dry_mass=34.4,
)

print(round(dm_lab, 2))  # 88.0
```

The dry matter and apparent moisture equations have
undergone documented original-source verification
under scientific review SV-D20-0001.

### Crude Protein Estimation

AnSciPy supports crude protein estimation from measured
nitrogen concentration using a specified nitrogen-to-protein
conversion factor.

```python
from anscipy.feeds import crude_protein

# Conventional feed analysis.
cp = crude_protein(3.2)

print(cp)
# 20.0

# Wheat grain conversion factor.
wheat_cp = crude_protein(
    nitrogen_percent=2,
    conversion_factor=5.70,
)

print(wheat_cp)
# 11.4

# Milk and milk products conversion factor.
milk_cp = crude_protein(
    nitrogen_percent=0.5,
    conversion_factor=6.38,
)

print(milk_cp)
# 3.19

# Crude protein equivalent of a nitrogen-rich material.
urea_cp_equivalent = crude_protein(46.6)

print(urea_cp_equivalent)
# 291.25
```

The conventional nitrogen-to-protein conversion factor
is 6.25, corresponding to an assumed average protein
nitrogen concentration of 16%.

Alternative conversion factors depend on the material
and applicable analytical convention.

The function does not automatically select a conversion
factor or perform laboratory nitrogen determination.

Nitrogen measurements obtained using different analytical
methods may differ.

Non-protein nitrogen contributes to the calculated crude
protein equivalent. Consequently, the calculated value
may exceed 100% for nitrogen-rich materials.

Crude protein equivalent does not necessarily represent
true protein mass, amino acid composition, digestibility
or protein quality.

The conversion equation has undergone documented
original-source verification under scientific review
SV-D20-0002, based on both the Kjeldahl and combustion
calculation sections of FAO (2011).

The examples use synthetic nitrogen concentrations
for computational demonstration.

### Scientific Unit Conversion

```python
from anscipy.core import convert_units

energy = convert_units(
    3200,
    "kilocalorie/kg",
    "megajoule/kg",
)

print(energy)  # 13.3888
```

### Nutrient Basis Conversions

AnSciPy supports nutrient concentration and feed mass
conversions between as-fed and dry matter reporting bases.

```python
from anscipy.feeds import (
    as_fed_mass,
    as_fed_to_dry_matter,
    convert_nutrient_basis,
    dry_matter_mass,
    dry_matter_to_as_fed,
)

# Convert as-fed crude protein to dry matter basis.
as_fed_to_dry_matter(20, 80)
# 25.0

# Convert dry matter crude protein to as-fed basis.
dry_matter_to_as_fed(25, 80)
# 20.0

# Standardise a nutrient to another moisture basis.
convert_nutrient_basis(20, 80, 90)
# 22.5

# Calculate dry matter in 100 kg of fresh feed.
dry_matter_mass(100, 70)
# 70.0

# Calculate fresh feed required for 70 kg of dry matter.
as_fed_mass(70, 70)
# 100.0
```

Concentration and mass units are preserved. These calculations
assume that the measured constituent is conserved and that
only water content changes.

### Detergent Fibre Analysis

AnSciPy provides functions for calculating detergent
fibre fractions and estimating non-fibre carbohydrates.

```python
from anscipy.feeds import (
    neutral_detergent_fibre,
    acid_detergent_fibre,
    acid_detergent_lignin,
    hemicellulose,
    cellulose,
    non_fibre_carbohydrate,
)

# Calculate fibre fractions from laboratory measurements.
ndf = neutral_detergent_fibre(1.0, 0.60)
adf = acid_detergent_fibre(1.0, 0.35)
adl = acid_detergent_lignin(1.0, 0.08, 0.02)

# Estimate fibre components by difference.
hemi = hemicellulose(ndf, adf)
cell = cellulose(adf, adl)

# Estimate protein-corrected non-fibre carbohydrate.
nfc = non_fibre_carbohydrate(
    dry_matter_percent=100,
    crude_protein_percent=12,
    ether_extract_percent=3,
    ash_percent=8,
    ndf_percent=ndf,
    ndicp_percent=2,
)

print(f"NDF: {ndf:.2f}%")
print(f"ADF: {adf:.2f}%")
print(f"ADL: {adl:.2f}%")
print(f"Hemicellulose: {hemi:.2f}%")
print(f"Cellulose: {cell:.2f}%")
print(f"NFC: {nfc:.2f}%")
```

Expected output:

```text
NDF: 60.00%
ADF: 35.00%
ADL: 6.00%
Hemicellulose: 25.00%
Cellulose: 29.00%
NFC: 19.00%
```

All composition measurements must use a consistent
reporting basis.

Fibre component estimates require compatible analytical
methods and appropriate residue corrections.

NFC is estimated by difference and is not a direct
measurement of carbohydrate composition or digestibility.

The example assumes NDF is corrected for residual ash and that the
2% neutral detergent insoluble crude protein (NDICP) is protein still
included in the reported NDF. Use zero NDICP only when additional
protein correction is unnecessary or negligible.

The examples use synthetic measurements for demonstration.

### Integrated Proximate Analysis

AnSciPy provides a structured interface for integrating
conventional proximate composition measurements.

```python
from anscipy.feeds import proximate_analysis

composition = proximate_analysis(
    dry_matter_percent=90,
    crude_protein_percent=18,
    ether_extract_percent=4,
    crude_fibre_percent=7,
    ash_percent=6,
)

print(composition.moisture_percent)
# 10.0

print(composition.organic_matter_percent)
# 84.0

print(composition.nitrogen_free_extract_percent)
# 55.0

print(composition.total_carbohydrate_percent)
# 62.0

print(composition.composition_total_percent)
# 100.0

# Convert the complete composition to dry matter basis.
dry_basis = composition.to_dry_matter_basis()

print(round(dry_basis.crude_protein_percent, 2))
# 20.0

# Restore the original as-fed reporting basis.
as_fed = dry_basis.to_as_fed_basis()

# Export the structured composition as a dictionary.
results = composition.to_dict()
```

The returned `ProximateComposition` object is immutable
and preserves the original sample dry matter percentage
during reporting basis conversions.

All input percentages must describe the same feed
sample on a consistent reporting basis.

Nitrogen-free extract and total carbohydrate are
estimated by difference rather than measured directly.

Composition closure is a mathematical consistency check
and does not establish independent analytical accuracy.

The example uses synthetic feed composition measurements.

## Scientific Validation

AnSciPy maintains a structured scientific knowledge registry
connecting computational functions to scientific equations,
references, assumptions, limitations and benchmark cases.

The project currently uses:

- Automated unit tests.
- Analytical benchmark tests.
- Boundary condition tests.
- Mathematical consistency tests.
- Documentation tests.
- Statement and branch coverage analysis.
- Original-source scientific equation examination.
- Structured scientific verification evidence.
- Scientific registry integrity validation.

Passing computational benchmarks does not replace independent
experimental validation or scientific peer review.

### Scientific Evidence and Registry Maintenance

The [YAML registries](registry/README.md) are authoritative. Equations
marked `source_verified` require documented verification evidence,
including the reference, review identifier, date, evidence type, source
locator and review document.

The validator checks evidence structure, reference associations
and supporting document paths; it does not independently
establish scientific truth.

The equation registry also carries a versioned applicability and evidence
matrix for every registered equation. It separates source verification from
independent numerical, laboratory, experimental and expert evidence, and
distinguishes shared feed-analysis arithmetic from method-restricted and
model-specific calculations. The matrix keeps the existing equation registry
schema version `1.0` and adds its own versioned metadata block for compatibility.
See the [matrix](docs/scientific/equation_applicability_matrix.md) and
[interpretation guide](docs/scientific/applicability_and_evidence.md). Generate
or check the Markdown with `python scripts/generate_equation_applicability_matrix.py --write`
and `--check`.

Completed original-source scientific reviews:

| Review | Scientific scope | Equations verified |
|---|---|---:|
| [SV-D20-0001](research/validation/equation_reviews/REF-0001_dry_matter_and_moisture.md) | Dry matter and apparent moisture | 3 |
| [SV-D20-0002](research/validation/equation_reviews/REF-0001_crude_protein.md) | Crude protein conversion | 1 |
| [SV-D20-0003](research/validation/equation_reviews/REF-0001_ash_organic_matter_ether_extract_crude_fibre.md) | Ash, organic matter, ether extract and crude fibre | 7 |
| [SV-D20-0004](research/validation/equation_reviews/REF-0002_REF-0003_carbohydrate_and_basis_conversions.md) | Carbohydrate estimates and basis conversions | 7 |
| [SV-D20-0005](research/validation/equation_reviews/REF-0001_detergent_fibre_relationships.md) | Detergent fibre and derived fractions | 5 |
| [SV-D20-0006](research/validation/equation_reviews/REF-0009_non_fibre_carbohydrate.md) | NFC composition residual and NRC relationship | 1 |
| [SV-D02-0001](research/validation/equation_reviews/ISO-27085_calcium_mass_balance.md) | Calcium digest mass-balance arithmetic cross-check | 1 |
| [SV-D02-0002](research/validation/equation_reviews/EU-2025-782_carbonate_equivalent.md) | Feed carbonate content as CaCO3 equivalent | 1 |
| **Total** | | **26** |

The completed reviews document scientific equation
provenance, source locations, mathematical agreement,
implementation comparisons, methodological assumptions
and scientific limitations.

See the [validation protocol](research/validation/validation_protocol.md)
for the distinction between computational verification, source verification,
independent numerical benchmarks, experimental validation and expert review.

See the [reference acquisition register](research/validation/reference_acquisition.md)
for scientific reference acquisition and review history.

### Developer Checks

```powershell
python scripts/validate_registry.py
python scripts/generate_equation_applicability_matrix.py --check
python -m ruff check .
python -m ruff format --check .
python -m pytest --cov=anscipy --cov=scripts --cov-branch --cov-report=term-missing -q
python -m pytest --doctest-modules src/anscipy -q
python -m build
python -m twine check dist/*
```

### Scientific Workbook

The master Excel workbook is a derived research resource, not the
authoritative registry. In a repository checkout containing the workbook,
run the following commands to preview and apply reference, equation and
verification overview updates:

```powershell
python scripts/sync_scientific_workbook.py
python scripts/sync_scientific_workbook.py --apply
```

The utility verifies candidate cell values and creates a backup before
replacement. Other registry collections require separate reconciliation.

Preservation of every Excel formatting property has not been established.

The 6 December 2026 workbook reconciliation confirmed:

- 21 worksheets retained.
- Two scientific registry worksheets updated.
- One project overview worksheet updated.
- Cell values in 18 unmanaged worksheets preserved.
- Four source-verified scientific equations at that reconciliation.

At the 17 December 2026 workbook reconciliation, the registry recorded 24
source-verified feed equations. A later calcium calculation record cross-check
does not retroactively change that workbook audit. Regenerate and reconcile the
workbook before claiming it reflects the current 26-equation registry.

## License

AnSciPy is distributed under the BSD 3-Clause License.

See the [LICENSE](LICENSE) file for details.

## Citation

If you use AnSciPy in academic or scientific research,
please refer to the [CITATION.cff](CITATION.cff) file.
