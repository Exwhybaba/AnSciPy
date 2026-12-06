# Scientific Equation Verification: Dry Matter and Moisture Analysis

## 1. Record Information

| Attribute | Value |
|---|---|
| Project | AnSciPy |
| Review identifier | SV-D20-0001 |
| Scientific domain | D20 — Feed Chemistry and Evaluation |
| Reference identifier | REF-0001 |
| Review date | 2026-12-04 |
| Software version | 0.1.0.dev0 |
| Baseline commit | 5f70a639b84e1506e533a912b527ed9175f505f6 |
| Review method | Original-source examination and computational comparison |
| Independent expert review | Pending |

## 2. Scientific Reference

Food and Agriculture Organization of the United Nations (2011). Quality Assurance for Animal Feed Analysis Laboratories. FAO Animal Production and Health Manual No. 14. Rome.

ISBN: 978-92-5-107050-5.

Source URL: https://www.fao.org/4/i2441e/i2441e00.pdf

Reviewed printed pages: 83–85.

Corresponding PDF pages: 95–97, using one-based page numbering.

## 3. Review Scope

The following scientific equations and computational functions are examined:

| Equation identifier | Function identifier | Function |
|---|---|---|
| EQ-D20-0001 | FN-D20-0001 | dry_matter |
| EQ-D20-0002 | FN-D20-0002 | moisture_content |
| EQ-D20-0003 | FN-D20-0003 | dry_matter_from_dish |

The review is restricted to gravimetric dry matter determination and the associated apparent moisture calculation.

## 4. Scientific Principle

Gravimetric dry matter determination estimates the proportion of sample material remaining after an appropriate controlled drying procedure.

The resulting mass is compared with the original sample mass to determine the dry matter percentage.

The mass lost during drying may include water and other volatile substances.

## 5. Source Location Verification

| Evidence | Printed page | PDF page | Section |
|---|---|---|---|
| Analytical principle | 83 | 95 | 1 |
| Method applicability | 83 | 95 | 2 |
| Laboratory equipment | 84 | 96 | 4 |
| Analytical procedure | 84 | 96 | 6 |
| Dry matter calculation | 84 | 96 | 7 |
| Moisture calculation | 85 | 97 | 7 |
| Quality control | 85 | 97 | 8 |
| Alternative drying conditions | 85 | 97 | 9.1 |
| Volatile compound losses | 85 | 97 | 9.2 |

These locations were examined in the original FAO publication.

## 6. EQ-D20-0001: Dry Matter Percentage

### Registered expression

DM (%) = (dry_mass / original_mass) × 100

### Mathematical derivation

The original FAO calculation uses three laboratory dish measurements:

- W1: Empty dish assembly mass.
- W2: Dish assembly and original sample mass.
- W3: Dish assembly and dried sample mass.

The original sample mass is W2 − W1.

The dried sample mass is W3 − W1.

Substitution into the original gravimetric equation establishes the mathematical equivalence of the registered expression.

### Implementation assessment

The dry_matter function:

- Requires positive original sample mass.
- Requires non-negative dried sample mass.
- Rejects dried sample mass greater than original sample mass.
- Calculates the percentage using consistent mass units.
- Returns the result on the original sample basis.

### Decision

Mathematical agreement with the original source is confirmed.

No mathematical implementation correction is required.

## 7. EQ-D20-0002: Apparent Moisture Percentage

### Registered expression

Apparent moisture (%) = 100 − DM (%)

### Implementation assessment

The moisture_content function validates the supplied dry matter percentage within the inclusive range of zero to 100.

The implementation subtracts dry matter percentage from 100.

Its existing documentation correctly identifies the result as apparent moisture and acknowledges potential losses of non-water volatile substances.

### Decision

Direct mathematical agreement with the original source is confirmed.

No mathematical implementation correction is required.

## 8. EQ-D20-0003: Dry Matter from Laboratory Dish Measurements

### Registered expression

DM (%) = ((dish_dry_mass − dish_mass) / (dish_original_mass − dish_mass)) × 100

### Variable correspondence

| Source variable | AnSciPy parameter |
|---|---|
| W1 | dish_mass |
| W2 | dish_original_mass |
| W3 | dish_dry_mass |

### Implementation assessment

The dry_matter_from_dish function:

- Requires positive empty dish mass.
- Requires the original combined mass to exceed empty dish mass.
- Rejects dried combined mass below empty dish mass.
- Rejects dried combined mass above original combined mass.
- Subtracts the empty dish mass from both combined measurements.
- Delegates the final percentage calculation to dry_matter.

### Decision

Direct mathematical agreement with the original source is confirmed.

No mathematical implementation correction is required.

## 9. Computational Constraints

The implemented constraints define the supported computational domain.

They protect against invalid mass relationships, negative net sample masses and division by zero.

These constraints do not independently establish that the laboratory measurements are accurate or that the selected drying procedure is scientifically appropriate.

## 10. Scientific Applicability

The equations are applicable to gravimetric feed sample measurements obtained using an appropriate analytical procedure.

The mathematical calculations are not inherently species-dependent.

However, drying conditions depend on sample characteristics. Ordinary feed ingredients, grains, silages and high-sugar feeds may require different analytical procedures.

AnSciPy does not currently determine the appropriate drying procedure automatically.

## 11. Scientific and Numerical Limitations

- Drying may remove volatile compounds other than water.
- Apparent moisture is not necessarily equivalent to true water content.
- Laboratory measurement uncertainty is not modelled.
- Sample preparation and analytical equipment suitability are not verified computationally.
- Subtraction of similar dish measurements may introduce floating-point cancellation errors.
- The functions do not assess whether constant sample mass has been achieved.
- The functions do not independently assess laboratory quality control compliance.

## 12. Computational and Laboratory Reporting Precision

The computational functions retain floating-point precision.

Laboratory-specific reporting requirements should be applied separately from the underlying calculations.

The FAO manual specifies one-decimal-place reporting for the relevant feed constituents.

This reporting requirement does not necessitate rounding intermediate computational results.

## 13. Quality Control Considerations

The original method describes duplicate sample analysis and the use of laboratory control samples.

These quality assurance procedures are distinct from the mathematical calculation of dry matter.

Future AnSciPy analytical chemistry and laboratory quality control functions may support the evaluation of replicate measurements, control samples and measurement uncertainty.

## 14. Discrepancy Assessment

| Identifier | Finding | Required action |
|---|---|---|
| DISC-D20-0001 | Mathematical expressions agree with source | No correction required |
| DISC-D20-0002 | Method-specific applicability could be documented more explicitly | Documentation improvement |
| DISC-D20-0003 | Confirmed source locations are not yet recorded as verified evidence | Registry update |
| DISC-D20-0004 | Computational precision and laboratory reporting precision should be distinguished | Documentation improvement |

No mathematical discrepancy was identified within the reviewed computational domain.

## 15. Independent Benchmark Assessment

Existing analytical benchmarks use synthetic numerical inputs.

These benchmarks establish computational agreement with specified mathematical expectations.

No independent experimental dataset or published worked example has been evaluated during this source review.

Independent scientific validation remains pending.

## 16. Verification Decision

| Equation | Mathematical source agreement | Registry scientific status | Independent validation |
|---|---|---|---|
| EQ-D20-0001 | Confirmed | source_verified | Pending |
| EQ-D20-0002 | Confirmed | source_verified | Pending |
| EQ-D20-0003 | Confirmed | source_verified | Pending |

The three equations have been registered as source verified
within the mathematical and methodological scope documented
in this review.

The scientific registry validation and verification audit
passed following the registration of supporting evidence.

REF-0001 remains partially reviewed because its remaining
associated analytical methods have not yet undergone
individual source examination.

This classification represents an internal, AI-assisted
original-source assessment and does not constitute
independent scientific approval.

## 17. Corrective Actions and Implementation Status

| Corrective action | Status |
|---|---|
| Record confirmed source locations | Completed |
| Improve methodological applicability documentation | Completed |
| Distinguish computational and laboratory reporting precision | Completed |
| Update the reference acquisition register | Completed |
| Update scientific equation verification records | Completed |
| Register supporting scientific evidence | Completed |
| Perform post-verification regression testing | Completed |
| Reconcile the master scientific knowledge workbook | Completed |
| Obtain independent expert review | Pending |

The computational implementation audit confirmed that the
14 examined function implementations remain unchanged.

All 1,043 feed chemistry tests and 29 package documentation
tests passed following the documentation improvements.

No mathematical correction has been identified for the
three reviewed equations.

On 6 December 2026, all 1,716 regression tests and 29 documentation
tests passed, with 100% measured coverage across 820 statements
and 334 branches. The workbook audit retained all 21 worksheets
and confirmed the three source-verified equations and their evidence.

The wheel and source distribution passed build and Twine checks.
All 19 required source resources were present; private PDFs and
the master workbook were excluded. The extracted source distribution
passed registry validation and 60 workbook tests using the existing
development environment. The wheel passed installation, dependency
checks and computational smoke tests in a fresh virtual environment.
A complete isolated source-distribution regression run has not been
performed. These results apply to the packages tested before the final
documentation edits.

## 18. Review Limitations

This review establishes mathematical agreement between the
examined computational expressions and the original
scientific source.

It does not establish independent experimental accuracy,
laboratory accreditation, measurement traceability or
independent expert approval.

The review was conducted using AI-assisted source examination
and computational comparison. Maintainer acceptance and
independent scientific review are distinct activities.

The recorded SHA-256 checksum supports consistency with the
previously recorded local publication file. It is not an
independently authenticated publisher checksum.

The registry verification status must be reconsidered if
subsequent scientific evidence identifies errors,
methodological inconsistencies or unsupported assumptions.

## 19. Conclusion

The three reviewed AnSciPy equations agree mathematically
with the gravimetric dry matter and apparent moisture
calculations described in REF-0001.

The corresponding scientific registry records have been
updated to source_verified and linked to supporting
scientific review SV-D20-0001.

The existing computational implementations require no
identified mathematical correction.

Workbook reconciliation, full regression testing and the scoped
distribution verification described in Section 17 are complete.
Final documentation reconciliation and the milestone commit remain pending.

Independent scientific and experimental validation remain
outstanding.
