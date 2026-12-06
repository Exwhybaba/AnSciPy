# AnSciPy

**Animal Science Python**

*Open-source scientific computing for Animal Science.*

## Overview

AnSciPy is an open-source Python library designed to provide scientifically grounded computational tools for Animal Science, agricultural research and livestock production.

The project aims to bridge the gap between established animal science knowledge and modern scientific computing by translating scientific equations, mathematical models, analytical methods and research techniques into accessible, reusable Python functions.

## Vision

To become a comprehensive, reliable and accessible scientific computing ecosystem for Animal Science worldwide.

## Mission

To empower animal scientists, researchers, students, educators and industry professionals with transparent, reproducible and scientifically validated computational tools.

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
infrastructure and initial feed chemistry modules are
under active development.

### Current Development Milestones

| Metric | Current status |
|---|---:|
| Registered scientific domains | 30 |
| Registered animal taxa | 25 |
| Registered scientific references | 9 |
| Registered scientific equations | 24 |
| Source-verified scientific equations | 3 |
| Equations pending source verification | 21 |
| Partially reviewed scientific references | 1 |
| Scientific references pending review | 8 |
| Implemented feed science functions | 25 |
| Registered validation records | 25 |
| Synthetic analytical benchmarks | 114 |
| Passing regression tests | 1,716 |
| Passing documentation tests | 29 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Executable statements covered | 820 / 820 |
| Branches covered | 334 / 334 |

Results recorded on 6 December 2026 using Python 3.11.9 on Windows.
Coverage includes the AnSciPy package, scientific registry validator
and workbook synchronisation script.

Original-source scientific verification is underway.
Three of the 24 registered scientific equations have
undergone documented original-source examination.

One scientific reference has been partially reviewed,
while eight references remain pending review.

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

### Scientific Readiness

The implemented functions have undergone computational
verification using automated tests and synthetic
analytical benchmarks.

Three registered scientific equations have undergone
documented original-source verification:

- EQ-D20-0001: Dry matter percentage.
- EQ-D20-0002: Apparent moisture percentage.
- EQ-D20-0003: Dry matter from laboratory dish measurements.

These equations are supported by scientific review
SV-D20-0001, based on the original FAO 2011 publication
Quality Assurance for Animal Feed Analysis Laboratories.

The remaining 21 equations require original-source
verification.

Source verification represents documented mathematical
and methodological agreement with the examined scientific
publication. It does not constitute independent
experimental validation, laboratory accreditation or expert approval.

Passing synthetic analytical benchmarks establishes
agreement with specified mathematical expectations.
It does not establish independent experimental accuracy,
laboratory method suitability or biological validity.

Independent laboratory validation and scientific
expert review remain pending.

AnSciPy is currently a pre-alpha research and
development project and is not yet intended for
production use or professional scientific
decision-making.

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
utilities and initial feed proximate analysis functions.

### Feed Chemistry

```python
from anscipy.feeds import (
    dry_matter,
    moisture_content,
    dry_matter_from_dish,
)

# Calculate dry matter percentage
dm = dry_matter(100, 88)
print(dm)  # 88.0

# Calculate apparent moisture percentage
moisture = moisture_content(dm)
print(moisture)  # 12.0

# Calculate dry matter from laboratory measurements
dm_lab = dry_matter_from_dish(
    dish_mass=30,
    dish_original_mass=35,
    dish_dry_mass=34.4,
)

print(round(dm_lab, 2))  # 88.0
```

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

### Nutrient basis conversions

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

### Detergent fibre analysis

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

### Integrated proximate analysis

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

- Automated unit tests
- Analytical benchmark tests
- Boundary condition tests
- Mathematical consistency tests
- Documentation tests
- Statement and branch coverage analysis

Passing computational benchmarks does not replace independent
experimental validation or scientific peer review.

### Scientific evidence and registry maintenance

The [YAML registries](registry/README.md) are authoritative. Equations
marked `source_verified` require documented verification evidence,
including the reference, review identifier, date, evidence type, source
locator and review document. The validator checks evidence structure,
reference associations and supporting document paths; it does not
independently establish scientific truth.

The first source review is [SV-D20-0001](research/validation/equation_reviews/REF-0001_dry_matter_and_moisture.md).
See the [validation protocol](research/validation/validation_protocol.md)
for the distinction between computational verification, source verification,
independent numerical benchmarks, experimental validation and expert review.

### Developer checks

```powershell
python scripts/validate_registry.py
python -m ruff check .
python -m ruff format --check .
python -m pytest --cov=anscipy --cov=scripts --cov-branch --cov-report=term-missing -q
python -m pytest --doctest-modules src/anscipy -q
```

### Scientific workbook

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

## License

AnSciPy is distributed under the BSD 3-Clause License.

See the [LICENSE](LICENSE) file for details.

## Citation

If you use AnSciPy in academic or scientific research,
please refer to the [CITATION.cff](CITATION.cff) file.
