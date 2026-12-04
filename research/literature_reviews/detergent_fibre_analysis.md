
# Detergent Fibre Analysis

## 1. Document Information

- Project: AnSciPy
- Scientific domain: D20 — Feed Chemistry and Evaluation
- Development phase: Phase 8, Part 7
- Target module: anscipy.feeds.fibre
- Author: Oyelayo Seye Daniel
- Date: 2026-12-04
- Review status: Preliminary literature review
- Implementation status: Planned
- Independent validation status: Pending

## 2. Introduction

Detergent fibre analysis provides an operational approach
to characterising structural components of animal feeds.

The conventional crude fibre method does not adequately
recover all plant cell wall constituents.

The detergent fibre system provides additional information
for evaluating feed composition, forage quality, rumen
function, potential digestibility and voluntary feed intake.

Detergent fibre fractions are method-dependent measurements
rather than chemically pure compounds.

## 3. Scientific Objectives

The objectives of this development stage are to:

1. Implement neutral detergent fibre calculations.
2. Implement acid detergent fibre calculations.
3. Implement acid detergent lignin calculations.
4. Estimate hemicellulose by difference.
5. Estimate cellulose by difference.
6. Estimate non-fibre carbohydrate.
7. Support scientifically appropriate residue corrections.
8. Establish computational validation procedures.
9. Document assumptions and analytical limitations.

## 4. Scientific References

### 4.1 FAO (2011)

Food and Agriculture Organization of the United Nations.

Quality Assurance for Animal Feed Analysis Laboratories.

FAO Animal Production and Health Manual No. 14.

Existing registry identifier: REF-0001.

Relevant sections:

- Neutral Detergent Fibre — Filtration Method,
  starting on printed page 101.
- Acid Detergent Fibre and Lignin — Filtration Method,
  starting on printed page 103.

URL:
https://www.fao.org/4/i2441e/i2441e00.pdf

Review status: Relevant sections identified.
Detailed calculation procedures require further review.

### 4.2 Van Soest, Robertson and Lewis (1991)

Methods for Dietary Fiber, Neutral Detergent Fiber,
and Nonstarch Polysaccharides in Relation to Animal
Nutrition.

Journal of Dairy Science, 74, 3583–3597.

DOI:
https://doi.org/10.3168/jds.S0022-0302(91)78551-2

Review status: Candidate reference.

### 4.3 Van Soest (1994)

Nutritional Ecology of the Ruminant.

Second edition.

Cornell University Press.

Review status: Candidate reference.

### 4.4 Mertens (2002)

Gravimetric Determination of Amylase-Treated Neutral
Detergent Fiber in Feeds with Refluxing in Beakers
or Crucibles: Collaborative Study.

Journal of AOAC International.

Review status: Candidate reference.

### 4.5 National Research Council (2001)

Nutrient Requirements of Dairy Cattle.

Seventh Revised Edition.

National Academy Press.

DOI:
https://doi.org/10.17226/9825

Relevant topic:

Non-fibre carbohydrate estimation and correction
for neutral detergent insoluble protein.

Review status: Relevant equation identified.
Full methodological review pending.

## 5. Neutral Detergent Fibre

### 5.1 Definition

Neutral detergent fibre (NDF) is the residue obtained
following treatment with an appropriate neutral
detergent analytical procedure.

It primarily represents structural plant material,
including cellulose, hemicellulose and lignin.

Depending on the method, the residue may contain
residual ash, protein or other material.

### 5.2 General gravimetric equation

NDF (%) = (corrected_residue_mass / sample_mass) × 100

The corrected residue must be prepared according to
the applicable analytical method.

### 5.3 Input variables

- sample_mass
- corrected_residue_mass

### 5.4 Scientific constraints

- Sample mass must be greater than zero.
- Corrected residue mass must be non-negative.
- Corrected residue mass must not exceed sample mass.
- All masses must use consistent units.

### 5.5 Analytical variants

NDF:
Neutral detergent fibre.

aNDF:
Neutral detergent fibre determined using
heat-stable alpha-amylase.

aNDFom:
Amylase-treated neutral detergent fibre corrected
for residual ash.

The ash-free residue is expressed relative to the original
analytical sample mass or its dry matter mass, depending
on the selected reporting basis.

The suffix "om" indicates residual ash correction.
It does not mean that the result is expressed as a
percentage of the sample's total organic matter.Amylase-treated neutral detergent fibre corrected
for residual ash and expressed as organic matter.

These measurements must not be treated as
automatically interchangeable.

## 6. Acid Detergent Fibre

### 6.1 Definition

Acid detergent fibre (ADF) is the residue obtained
following an appropriate acid detergent procedure.

The residue primarily contains cellulose and lignin,
with possible residual ash and other contaminants.

### 6.2 General gravimetric equation

ADF (%) = (corrected_residue_mass / sample_mass) × 100

### 6.3 Scientific constraints

- Sample mass must be greater than zero.
- Corrected residue mass must be non-negative.
- Corrected residue mass must not exceed sample mass.
- All masses must use consistent units.

### 6.4 Limitations

ADF is an operational analytical fraction.

ADF alone does not directly measure digestibility.

Empirical relationships between ADF and digestibility
require separate model specifications and validation.

## 7. Acid Detergent Lignin

### 7.1 Definition

Acid detergent lignin (ADL) is an operational
measurement of the organic residue remaining
after the applicable lignin determination procedure.

Residual mineral matter must be accounted for
according to the analytical method.

### 7.2 General gravimetric equation

ADL (%) =
    ((dry_residue_mass - ash_mass) / sample_mass) × 100

### 7.3 Input variables

- sample_mass
- dry_residue_mass
- ash_mass

### 7.4 Scientific constraints

- Sample mass must be greater than zero.
- Dry residue mass must be non-negative.
- Ash mass must be non-negative.
- Ash mass must not exceed dry residue mass.
- Net lignin residue must not exceed sample mass.

### 7.5 Limitations

ADL does not necessarily represent the total
chemical lignin content of every feed material.

Recovery depends on the analytical procedure
and characteristics of the sample.

## 8. Hemicellulose Estimation

### 8.1 Equation

Hemicellulose (%) = NDF (%) - ADF (%)

### 8.2 Scientific constraints

- NDF and ADF must use the same reporting basis.
- Both measurements must be methodologically compatible.
- NDF must be greater than or equal to ADF
  for a non-negative difference estimate.

### 8.3 Limitations

Hemicellulose is estimated by difference.

Differences in ash, protein and analytical recovery
may affect the calculated result.

The function does not directly measure
individual hemicellulose polysaccharides.

## 9. Cellulose Estimation

### 9.1 Equation

Cellulose (%) = ADF (%) - ADL (%)

### 9.2 Scientific constraints

- ADF and ADL must use the same reporting basis.
- Residue corrections must be compatible.
- ADF must be greater than or equal to ADL
  for a non-negative difference estimate.

### 9.3 Limitations

Cellulose is estimated by difference.

Residual ash, protein and analytical losses
may affect the result.

The estimate must not be interpreted as a
direct chemical measurement of pure cellulose.

## 10. Non-Fibre Carbohydrate

### 10.1 Definition

Non-fibre carbohydrate (NFC) is an estimated
carbohydrate fraction calculated by difference.

It may include starch, sugars, pectins and
other non-NDF organic constituents.

It is not equivalent to directly measured starch
or sugar concentration.

### 10.2 Conventional equation

On a dry matter basis:

NFC (%) = 100 - (CP + EE + Ash + NDF)

### 10.3 Protein-corrected equation

NFC (%) = 100 - (CP + EE + Ash + NDF - NDICP)

Where:

- CP = crude protein percentage.
- EE = ether extract percentage.
- Ash = total ash percentage.
- NDF = neutral detergent fibre percentage.
- NDICP = neutral detergent insoluble crude protein.

All concentrations must be expressed as percentages
of the same sample dry matter.

### 10.4 Generalised reporting basis

NFC (%) = DM - (CP + EE + Ash + NDF - NDICP)

Where DM is the dry matter percentage of the
selected reporting basis.

For a dry matter basis, DM equals 100.

This generalisation is derived from the
conventional dry matter equation.

### 10.5 Scientific constraints

- All composition inputs must be non-negative.
- All inputs must use the same reporting basis.
- NDICP must not exceed NDF.
- NDICP must not exceed total crude protein.
- Corrected composition must not exceed dry matter.
- Calculated NFC must be non-negative.

### 10.6 Limitations

Residual protein and ash within NDF may cause
double counting.

Protein correction must not be applied twice.

NDF residue conventions must be compatible
with the selected NFC equation.

Feeds containing substantial non-protein nitrogen,
including added urea, may require specialised
NFC equations.

Such adjustments are outside the initial
implementation scope.

NFC is not a direct measurement of digestibility.

## 11. Reporting Basis

All fibre fractions must be expressed using
consistent sample and reporting bases.

Supported reporting conventions include:

- As-fed basis.
- Dry matter basis.
- Standardised moisture basis.

The existing anscipy.feeds.basis module can be
used to convert nutrient concentrations between
appropriate reporting bases.

Moisture itself must not be converted using
the conserved nutrient concentration equation.

## 12. Proposed Function Specifications

| Function ID | Function name |
|---|---|
| FN-D20-0019 | neutral_detergent_fibre |
| FN-D20-0020 | acid_detergent_fibre |
| FN-D20-0021 | acid_detergent_lignin |
| FN-D20-0022 | hemicellulose |
| FN-D20-0023 | cellulose |
| FN-D20-0024 | non_fibre_carbohydrate |

Target module:

anscipy.feeds.fibre

All functions will initially accept scalar
numerical inputs and return floating-point results.

## 13. Preliminary Analytical Examples

The following examples are synthetic and are
not independent experimental observations.

### Example 1: Neutral detergent fibre

Sample mass = 1.0 g

Corrected residue mass = 0.40 g

NDF = (0.40 / 1.0) × 100

Expected result = 40%

### Example 2: Acid detergent fibre

Sample mass = 1.0 g

Corrected residue mass = 0.25 g

ADF = (0.25 / 1.0) × 100

Expected result = 25%

### Example 3: Acid detergent lignin

Sample mass = 1.0 g

Dry residue mass = 0.07 g

Ash mass = 0.02 g

ADL = ((0.07 - 0.02) / 1.0) × 100

Expected result = 5%

### Example 4: Hemicellulose

NDF = 40%

ADF = 25%

Hemicellulose = 40 - 25

Expected result = 15%

### Example 5: Cellulose

ADF = 25%

ADL = 5%

Cellulose = 25 - 5

Expected result = 20%

### Example 6: Conventional NFC

Dry matter = 100%

Crude protein = 18%

Ether extract = 4%

Ash = 8%

NDF = 40%

NFC = 100 - (18 + 4 + 8 + 40)

Expected result = 30%

### Example 7: Protein-corrected NFC

Dry matter = 100%

Crude protein = 18%

Ether extract = 4%

Ash = 8%

NDF = 40%

NDICP = 3%

NFC = 100 - (18 + 4 + 8 + 40 - 3)

Expected result = 33%

This example assumes compatible residue conventions
and that NDICP has not already been removed from NDF.

## 14. Validation Strategy

Validation will include:

1. Synthetic analytical benchmarks.
2. Boundary condition testing.
3. Invalid input testing.
4. Scientific domain constraint testing.
5. Floating-point precision testing.
6. Reporting basis consistency testing.
7. Fibre fraction relationship testing.
8. Published numerical benchmarks.
9. Independent laboratory data comparison.
10. Expert scientific review.

Synthetic benchmarks establish computational
correctness against specified equations.

They do not establish independent experimental
validity.

## 15. Software Quality Requirements

- Complete scientific docstrings.
- Traceable scientific equation identifiers.
- Traceable scientific reference identifiers.
- Automated unit tests.
- Registered analytical benchmarks.
- Ruff linting compliance.
- Ruff formatting compliance.
- Target of 100% statement and branch coverage.
- Clean Git working tree after implementation.

## 16. Outstanding Research Questions

- Exact residue corrections for each analytical method.
- Treatment of analytical blanks.
- Compatibility of sequential and separate analyses.
- Ash correction conventions.
- Protein correction conventions.
- NFC estimation for urea-containing feeds.
- Measurement uncertainty and analytical repeatability.
- Independent experimental benchmark availability.

## 17. Review Conclusion

The detergent fibre system provides a scientific
foundation for additional feed evaluation functions
within AnSciPy.

The initial implementation will focus on transparent
gravimetric calculations and composition estimates.

Laboratory procedures, analytical recovery,
digestibility prediction and animal performance
models will require separate scientific specifications.

Implementation must preserve the distinction between
measured quantities, calculated estimates and
independently validated scientific results.



## Implementation and Verification Results

### Implementation

The initial detergent fibre analysis module has been
implemented in:

`src/anscipy/feeds/fibre.py`

The module provides six scientific functions:

- Neutral detergent fibre (NDF)
- Acid detergent fibre (ADF)
- Acid detergent lignin (ADL)
- Hemicellulose estimation
- Cellulose estimation
- Non-fibre carbohydrate (NFC) estimation

### Computational Verification

Verification completed on 4 December 2026.

| Verification metric | Result |
|---|---:|
| Dedicated fibre tests | 232 passed |
| New analytical benchmarks | 30 passed |
| Cumulative analytical benchmarks | 108 passed |
| Complete automated test suite | 882 passed |
| Documentation tests | 24 passed |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Scientific registry checks | Passed |
| Static code analysis | Passed |

### Scientific Consistency

The implemented functions have been tested for:

- Gravimetric calculation accuracy.
- Consistency across equivalent mass units.
- Invalid and non-finite numerical inputs.
- Physically inconsistent residue measurements.
- Fibre fraction relationships.
- Neutral detergent insoluble crude protein correction.
- Floating-point rounding tolerance.
- As-fed and dry matter reporting basis consistency.
- Integrated forage composition calculations.

### Scientific Limitations

Successful computational verification does not constitute
independent experimental validation.

Detergent fibre fractions are operationally defined by
their analytical methods.

Hemicellulose and cellulose estimates obtained by
difference require compatible analytical methods,
reporting bases and residue corrections.

Non-fibre carbohydrate estimation requires consistent
accounting for residual ash and protein in NDF.
Protein already excluded from the NDF measurement
must not be subtracted again.

The current implementation does not independently
verify laboratory procedures, analytical method
compatibility or measurement uncertainty.

Specialised corrections for urea-containing feeds
are outside the scope of the initial implementation.

### Outstanding Research

- Complete detailed review of registered scientific sources.
- Verify method-specific residue and blank corrections.
- Obtain independent laboratory measurements.
- Compare results against published analytical examples.
- Assess analytical uncertainty and reproducibility.
- Obtain expert review from animal nutrition researchers.

### Current Validation Classification

Computationally verified using synthetic analytical
benchmarks.

Independent scientific and experimental validation
remains pending.
