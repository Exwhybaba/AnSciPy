
# Integrated Proximate Analysis

## 1. Document Information

| Field | Description |
|---|---|
| Project | AnSciPy |
| Scientific domain | D20 - Feed Chemistry and Evaluation |
| Development phase | Phase 8 |
| Development part | Part 8 - Integrated Proximate Analysis |
| Author | Oyelayo Seye Daniel |
| Date | 4 December 2026 |
| Document status | Preliminary scientific review |
| Implementation status | Implemented; final regression verification pending |
| Independent validation | Pending |

## 2. Introduction

Proximate analysis is a conventional analytical system used
to characterise the chemical composition and nutritional
properties of animal feeds.

The system partitions feed composition into moisture,
crude protein, ether extract, crude fibre, crude ash
and nitrogen-free extract.

Although these components provide useful information
for animal nutrition and feed evaluation, they are
operationally defined analytical fractions rather than
exact measurements of individual chemical constituents.

AnSciPy currently provides individual computational
functions for determining these components.

Integrated proximate analysis aims to combine these
functions into a coordinated scientific interface that
supports composition validation, reporting basis
conversion, structured results and reproducible analysis.

## 3. Scientific Objectives

The objectives of this development stage are to:

1. Integrate existing proximate analysis functions.
2. Provide a structured representation of feed composition.
3. Validate the consistency of supplied measurements.
4. Calculate derived feed composition parameters.
5. Support as-fed and dry matter reporting bases.
6. Prevent inappropriate double-counting of nutrients.
7. Provide reusable results for downstream scientific
   calculations.
8. Support integration with research notebooks,
   feed formulation systems and analytical applications.
9. Establish reproducible computational benchmarks.
10. Document scientific assumptions and limitations.

## 4. Scientific References

The following references provide the preliminary
scientific foundation for integrated proximate analysis.

| Reference ID | Reference | Relevance |
|---|---|---|
| REF-0001 | FAO, Quality Assurance for Animal Feed Analysis Laboratories (2011) | Laboratory analytical methods |
| REF-0002 | FAO, Nutrition of Fish and Crustaceans: A Laboratory Manual | Proximate analysis and NFE |
| REF-0003 | Cherian, A Guide to the Principles of Animal Nutrition | Animal nutrition and feed composition |
| REF-0004 | Penn State Extension, How's Your Forage Quality This Year? | Nutrient reporting bases |
| REF-0005 | Penn State Extension, Determining Forage Dry Matter | Dry matter and feed mass |
| REF-0006 | Van Soest, Robertson and Lewis (1991) | Detergent fibre methodology |
| REF-0007 | Van Soest, Nutritional Ecology of the Ruminant (1994) | Fibre composition and interpretation |
| REF-0008 | Mertens (2002) | Amylase-treated neutral detergent fibre |
| REF-0009 | NRC, Nutrient Requirements of Dairy Cattle (2001) | Nutrient composition and NFC estimation |

These references are already registered in the AnSciPy
scientific knowledge registry.

Detailed source verification, including confirmation of
specific equations, page numbers and methodological
requirements, remains outstanding for the registered references.

Registration of a reference does not establish that every
associated scientific claim has been independently verified.

## 5. Conventional Proximate Analysis System

The conventional proximate analysis system partitions
feed composition into the following fractions:

- Moisture
- Crude protein (CP)
- Ether extract (EE)
- Crude fibre (CF)
- Crude ash
- Nitrogen-free extract (NFE)

Dry matter consists of the operationally defined
non-moisture components of the feed.

Organic matter is estimated as the difference between
dry matter and crude ash.

Total carbohydrate by difference consists of crude fibre
and nitrogen-free extract within the conventional
proximate analysis framework.

### Conceptual Composition Structure

    Feed Sample
    |
    |-- Moisture
    |
    |-- Dry Matter
        |
        |-- Ash
        |
        |-- Organic Matter
            |
            |-- Crude Protein
            |-- Ether Extract
            |-- Crude Fibre
            |-- Nitrogen-Free Extract

This structure represents an operational composition
model rather than an exact chemical classification.

## 6. Scientific Input Parameters

The integrated analysis interface accepts
the following measured composition parameters:

| Parameter | Symbol | Unit |
|---|---|---|
| Dry matter | DM | Percent |
| Crude protein | CP | Percent |
| Ether extract | EE | Percent |
| Crude fibre | CF | Percent |
| Crude ash | Ash | Percent |

All composition parameters must refer to the same
representative feed sample and reporting basis.

The implementation accepts calculated
composition percentages rather than raw laboratory
instrument measurements.

Existing AnSciPy analytical functions can be used
to calculate these percentages before integrated
analysis is performed.

## 7. Mathematical Relationships

### 7.1 Apparent Moisture Content

Equation:

    Moisture = 100 - DM

Existing equation reference:

    EQ-D20-0002

Existing computational function:

    moisture_content()

Apparent moisture is calculated as the complement
of measured dry matter.

The estimate may include volatile compounds lost
during the drying procedure.

### 7.2 Organic Matter

Equation:

    OM = DM - Ash

Existing equation reference:

    EQ-D20-0007

Existing computational function:

    organic_matter()

Dry matter and ash must be expressed on the same
reporting basis.

### 7.3 Nitrogen-Free Extract

Equation:

    NFE = DM - (CP + EE + CF + Ash)

Existing equation reference:

    EQ-D20-0012

Existing computational function:

    nitrogen_free_extract()

Nitrogen-free extract is estimated by difference
rather than direct laboratory measurement.

Analytical errors in the measured components may
accumulate in the calculated NFE value.

### 7.4 Total Carbohydrate by Difference

Equation:

    CHO = DM - (CP + EE + Ash)

Equivalent relationship:

    CHO = CF + NFE

Existing equation reference:

    EQ-D20-0013

Existing computational function:

    total_carbohydrate()

The result is an operational carbohydrate estimate.

It must not be interpreted as a direct measurement
of chemically defined total carbohydrates.

### 7.5 Dry Matter Composition Balance

Equation:

    DM = CP + EE + CF + Ash + NFE

This relationship follows from the definition of
nitrogen-free extract by difference.

### 7.6 Total Composition Balance

Equation:

    Total = Moisture + CP + EE + CF + Ash + NFE

Expected relationship:

    Total = 100

Because nitrogen-free extract is calculated by difference,
composition closure is an algebraic property of the
calculation.

A total composition of approximately 100 percent does not
independently demonstrate the accuracy of the underlying
laboratory measurements.

### 7.7 Organic Matter Composition Balance

Equation:

    OM = CP + EE + CF + NFE

Equivalent relationship:

    OM = DM - Ash

These relationships should remain consistent within
the numerical tolerance of the implementation.

## 8. Scientific Input Validation

### 8.1 Numerical Validation

All input parameters must be:

- Real numerical values.
- Finite.
- Non-negative.
- Expressed as percentages between zero and 100.

Boolean values, strings, missing values, NaN and
infinite values must be rejected.

### 8.2 Individual Composition Constraints

Each supplied non-moisture component must not
exceed the available dry matter.

    CP <= DM

    EE <= DM

    CF <= DM

    Ash <= DM

### 8.3 Combined Composition Constraints

The sum of the supplied proximate components must
not exceed dry matter.

    CP + EE + CF + Ash <= DM

An inconsistent composition must raise an appropriate
ScientificDomainError.

The implementation must not silently normalise
scientifically inconsistent measurements.

### 8.4 Floating-Point Tolerance

The integrated composition model uses a relative numerical
tolerance of 1.0e-14, scaled by the dry matter percentage.

    tolerance = dry_matter_percent * 1.0e-14

A composition is rejected when the sum of its measured
components exceeds dry matter by more than this tolerance.

The underlying carbohydrate difference functions retain
their absolute numerical tolerance of 1.0e-12 percentage
points. Both constraints apply.

These tolerances address floating-point rounding only.
They do not represent laboratory measurement uncertainty,
analytical precision or acceptable experimental error.

### 8.5 Crude Protein Limitations

Crude protein is estimated from measured nitrogen
using a nitrogen-to-protein conversion factor.

Crude protein equivalents may not represent the
actual mass of true protein.

Certain nitrogen-rich materials may produce crude
protein equivalent values that exceed conventional
composition limits.

Such materials are outside the scope of the initial
integrated proximate composition model.

## 9. Nutrient Reporting Bases

Feed composition may be expressed on different
reporting bases.

### 9.1 As-Fed Basis

The as-fed basis expresses nutrient concentrations
relative to the total mass of feed, including moisture.

For example:

    Dry matter = 90%
    Moisture = 10%
    Crude protein = 18%

### 9.2 Dry Matter Basis

The dry matter basis expresses nutrient concentrations
relative to the dry matter mass of the feed.

The dry matter concentration of the reporting basis
is therefore 100 percent.

### 9.3 As-Fed to Dry Matter Conversion

Equation:

    Concentration_DM = Concentration_AF * 100 / DM

Existing equation reference:

    EQ-D20-0014

Existing computational function:

    as_fed_to_dry_matter()

### 9.4 Dry Matter to As-Fed Conversion

Equation:

    Concentration_AF = Concentration_DM * DM / 100

Existing equation reference:

    EQ-D20-0015

Existing computational function:

    dry_matter_to_as_fed()

### 9.5 General Reporting Basis Conversion

Equation:

    Target concentration =
        Source concentration * Target DM / Source DM

Existing equation reference:

    EQ-D20-0016

Existing computational function:

    convert_nutrient_basis()

### 9.6 Conversion Requirements

Reporting basis conversion assumes that:

- The measured constituent is conserved.
- Only the water content or reporting denominator changes.
- No nutrient degradation or physical loss occurs.
- The source dry matter concentration is greater than zero.

Conversion from a zero dry matter source is undefined.

The original measured dry matter should be preserved
as metadata when converting a composition to a dry
matter reporting basis.

Moisture calculated for a dry matter reporting basis
must not be confused with the original sample moisture.

## 10. Structured Scientific Results

The implementation provides an immutable scientific result
object using a frozen, slotted Python dataclass.

Class name:

    ProximateComposition

### 10.1 Measured Composition Fields

- dry_matter_percent
- crude_protein_percent
- ether_extract_percent
- crude_fibre_percent
- ash_percent

### 10.2 Derived Composition Fields

- moisture_percent
- organic_matter_percent
- nitrogen_free_extract_percent
- total_carbohydrate_percent
- composition_total_percent

### 10.3 Scientific Metadata

The result stores the following metadata:

- `basis`: either `as_fed` or `dry_matter`.
- `original_dry_matter_percent`: original sample dry matter.

Composition fields are expressed in percent, as indicated
by their names. There is no separate units metadata field.

On an as-fed basis, original dry matter equals current dry
matter. On a dry matter basis, current dry matter is 100
and original dry matter must be supplied and positive.

### 10.4 Immutability

The result object should prevent direct modification
of validated composition values.

Conversion to a different reporting basis produces a new
validated result object. Conversion to the existing basis
returns the same immutable object.

Direct construction of the result object must not
allow invalid scientific compositions to bypass
the validation system.

### 10.5 Data Export

The result object should support conversion into
a standard Python dictionary.

This will facilitate integration with:

- Pandas DataFrames.
- JSON-compatible data structures.
- Research notebooks.
- Laboratory information systems.
- Feed formulation software.
- External scientific applications.

## 11. Computational Interface

The following interfaces are implemented.

### 11.1 Integrated Proximate Analysis

    proximate_analysis(
        dry_matter_percent,
        crude_protein_percent,
        ether_extract_percent,
        crude_fibre_percent,
        ash_percent
    )

Expected return type:

    ProximateComposition

### 11.2 Dry Matter Basis Conversion

    composition.to_dry_matter_basis()

Expected return type:

    ProximateComposition

### 11.3 As-Fed Basis Conversion

    composition.to_as_fed_basis()

Expected return type:

    ProximateComposition

Conversion uses the stored original sample dry matter.
The method does not accept a target dry matter argument.

### 11.4 Dictionary Export

    composition.to_dict()

Expected return type:

    dict

The factory accepts as-fed percentages. Direct construction
of ProximateComposition also supports dry matter basis data
with the required metadata.

## 12. Detergent Fibre Integration

AnSciPy also provides detergent fibre calculations,
including:

- Neutral detergent fibre (NDF).
- Acid detergent fibre (ADF).
- Acid detergent lignin (ADL).
- Hemicellulose estimation.
- Cellulose estimation.
- Non-fibre carbohydrate (NFC) estimation.

These fractions provide additional information about
feed composition and plant cell wall constituents.

However, detergent fibre fractions overlap with
conventional proximate analysis fractions.

NDF, ADF and ADL must not be added directly to the
conventional proximate composition balance.

### 12.1 Non-Fibre Carbohydrate

A protein-corrected NFC estimate may be expressed as:

    NFC = DM - (CP + EE + Ash + NDF - NDICP)

Where NDICP represents neutral detergent insoluble
crude protein expressed on the same sample basis.

The NDF value used in this expression must have
appropriate residual ash correction.

The NDICP correction must only account for protein
still included in the supplied NDF measurement.

If the supplied NDF value already excludes neutral detergent
insoluble crude protein, the NDICP correction must not be
added again.

A zero NDICP correction is appropriate only when additional
protein correction is unnecessary or negligible.

### 12.2 Integration Strategy

Detergent fibre results should be represented as
supplementary composition information rather than
additional independent proximate fractions.

The integrated proximate composition object
focuses on the conventional proximate system.

Optional detergent fibre integration will be considered
separately to avoid unnecessary complexity and
scientific double-counting.

## 13. Synthetic Analytical Examples

### 13.1 Standard Feed Composition

Input measurements on an as-fed basis:

| Parameter | Value (%) |
|---|---:|
| Dry matter | 90 |
| Crude protein | 18 |
| Ether extract | 4 |
| Crude fibre | 7 |
| Ash | 6 |

Calculated moisture:

    100 - 90 = 10%

Calculated organic matter:

    90 - 6 = 84%

Calculated nitrogen-free extract:

    90 - (18 + 4 + 7 + 6) = 55%

Calculated total carbohydrate:

    90 - (18 + 4 + 6) = 62%

Calculated composition balance:

    10 + 18 + 4 + 7 + 6 + 55 = 100%

### 13.2 Dry Matter Basis Conversion

Using the same sample:

| Component | As-fed (%) | Dry matter basis (%) |
|---|---:|---:|
| Dry matter | 90.0000 | 100.0000 |
| Moisture of reporting basis | 10.0000 | 0.0000 |
| Crude protein | 18.0000 | 20.0000 |
| Ether extract | 4.0000 | 4.4444 |
| Crude fibre | 7.0000 | 7.7778 |
| Ash | 6.0000 | 6.6667 |
| Nitrogen-free extract | 55.0000 | 61.1111 |
| Organic matter | 84.0000 | 93.3333 |
| Total carbohydrate | 62.0000 | 68.8889 |

Values are rounded for presentation only.

The implementation should retain full available
floating-point precision.

### 13.3 Complete Dry Matter Sample

Input:

    DM = 100
    CP = 20
    EE = 5
    CF = 10
    Ash = 8

Expected results:

    Moisture = 0
    Organic matter = 92
    Nitrogen-free extract = 57
    Total carbohydrate = 67
    Composition total = 100

### 13.4 Zero Dry Matter Boundary

Input:

    DM = 0
    CP = 0
    EE = 0
    CF = 0
    Ash = 0

Expected results:

    Moisture = 100
    Organic matter = 0
    Nitrogen-free extract = 0
    Total carbohydrate = 0
    Composition total = 100

This is a mathematical boundary case, not a typical
animal feed sample.

Conversion to a dry matter basis must be rejected.

### 13.5 Inconsistent Composition

Input:

    DM = 80
    CP = 40
    EE = 20
    CF = 15
    Ash = 10

Combined composition:

    40 + 20 + 15 + 10 = 85%

The combined components exceed the available
dry matter by five percentage points.

Expected behaviour:

    Raise ScientificDomainError

The implementation must not return a negative NFE
or silently adjust the supplied measurements.

## 14. Computational Architecture

The implementation structure is:

    src/anscipy/feeds/
        __init__.py
        proximate.py
        basis.py
        fibre.py
        composition.py

The composition module reuses existing proximate analysis
functions and core input validators. Basis conversions use
direct ratio arithmetic within the composition class rather
than calling the general basis conversion functions.

Existing scientific equations should not be
duplicated unnecessarily.

The computational workflow is:

    Composition inputs
            |
    Numerical validation
            |
    Scientific consistency validation
            |
    Existing scientific functions
            |
    Derived composition calculations
            |
    Immutable composition result
            |
    Reporting basis conversion and export

## 15. Validation Strategy

The following procedures define computational verification.
Final regression verification remains pending.

### 15.1 Analytical Benchmark Tests

Compare calculated composition values against
independently hand-calculated synthetic examples.

### 15.2 Input Validation Tests

Verify rejection of:

- Negative values.
- Percentages above 100.
- Boolean values.
- Strings.
- Missing values.
- NaN.
- Positive and negative infinity.

### 15.3 Scientific Constraint Tests

Verify rejection of:

- Individual components exceeding dry matter.
- Combined components exceeding dry matter.
- Undefined reporting basis conversions.
- Inconsistent reporting basis metadata.

### 15.4 Mathematical Consistency Tests

Verify the following relationships:

    Moisture + DM = 100

    OM + Ash = DM

    CF + NFE = Total carbohydrate

    CP + EE + CF + Ash + NFE = DM

    Moisture + CP + EE + CF + Ash + NFE = 100

These are mathematical consistency tests rather
than independent experimental validation.

### 15.5 Reporting Basis Tests

Verify:

- As-fed to dry matter conversion.
- Dry matter to as-fed conversion.
- Round-trip conversion consistency.
- Preservation of original sample dry matter.
- Correct handling of zero dry matter.
- Preservation of composition relationships.

### 15.6 Structured Result Tests

Verify:

- Correct result field values.
- Result immutability.
- Validation during object construction.
- Dictionary export.
- Preservation of scientific metadata.
- Creation of independent result objects when the basis changes,
  and identity preservation when the basis is unchanged.

### 15.7 Integration Tests

Verify that the composition module remains consistent
with the existing proximate analysis and nutrient
basis conversion modules.

### 15.8 Code Quality Requirements

The implementation should satisfy:

- Ruff static analysis.
- Ruff formatting checks.
- Automated unit tests.
- Documentation tests.
- Scientific registry checks.
- Statement coverage requirements.
- Branch coverage requirements.

The development target is 100 percent statement
and branch coverage.

Code coverage is a software quality metric and
does not establish scientific accuracy.

## 16. Scientific Assumptions

The initial integrated analysis assumes that:

1. All measurements represent the same feed sample.
2. All components use a consistent reporting basis.
3. Laboratory measurements have been obtained using
   appropriate analytical procedures.
4. Measured components are suitable for the conventional
   proximate composition model.
5. Moisture is estimated from measured dry matter.
6. NFE and total carbohydrate are calculated by difference.
7. Nutrient basis conversion conserves the measured
   constituent.
8. No nutrient loss occurs during mathematical
   reporting basis conversion.
9. Analytical uncertainty is not explicitly modelled.

## 17. Scientific Limitations

The integrated analysis does not:

- Perform physical laboratory analysis.
- Verify the quality of laboratory measurements.
- Determine true protein concentration.
- Directly measure carbohydrate composition.
- Determine individual mineral concentrations.
- Estimate nutrient digestibility.
- Estimate metabolisable energy.
- Determine animal nutrient requirements.
- Assess feed safety.
- Determine biological nutrient availability.
- Automatically establish analytical method compatibility.
- Quantify laboratory measurement uncertainty.

A mathematically balanced composition may still
contain inaccurate laboratory measurements.

At extreme floating-point magnitudes, rounding and underflow
can affect basis conversion and round-trip consistency.

The conventional proximate analysis system may
also be unsuitable for certain specialised materials,
including concentrated non-protein nitrogen sources.

## 18. Scientific Registry Integration

The integrated composition interface is registered as
FN-D20-0025, referencing EQ-D20-0002, EQ-D20-0007,
EQ-D20-0012 and EQ-D20-0013. VAL-D20-0025 defines six
synthetic structured analytical benchmark cases.

Existing scientific equations should be reused where
appropriate.

New equation identifiers should only be introduced
for genuinely distinct mathematical relationships.

Integrated computational interfaces may reference
multiple existing scientific equations.

The registry structure supports structured return types
and multi-equation scientific functions. The registered
return fields include ten percentage fields and two
metadata fields.

Any such extension must preserve compatibility
with existing registry records.

## 19. Future Scientific Extensions

Potential future extensions include:

- Raw laboratory measurement objects.
- Integrated detergent fibre composition.
- Amino acid composition.
- Fatty acid composition.
- Mineral composition.
- Vitamin composition.
- Energy evaluation.
- Digestibility estimation.
- Analytical uncertainty propagation.
- Replicate laboratory measurements.
- Batch feed composition analysis.
- Pandas and NumPy integration.
- Feed composition databases.
- Laboratory quality assurance.
- Feed formulation integration.

These capabilities are outside the initial
implementation scope.

## 20. Outstanding Scientific Research

The following activities remain outstanding:

- Complete direct verification of registered references.
- Audit previously recorded source verification statuses.
- Confirm method-specific analytical requirements.
- Obtain independent published analytical examples.
- Obtain laboratory feed composition measurements.
- Evaluate analytical uncertainty and reproducibility.
- Compare computational results with independent
  laboratory calculations.
- Obtain expert review from animal nutrition researchers.
- Establish independent scientific validation protocols.

## 21. Conclusion

Integrated proximate analysis provides a unified
computational interface for conventional feed
composition analysis within AnSciPy.

The implementation combines existing scientific
functions into a structured, validated and reusable
scientific result.

It establishes a foundation for subsequent
development in animal nutrition, feed evaluation,
digestibility, bioenergetics and feed formulation.

Computational verification and independent scientific
validation will remain explicitly distinguished
throughout the development process.
