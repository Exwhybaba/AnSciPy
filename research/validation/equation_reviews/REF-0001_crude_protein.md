# Scientific source review: Crude protein

## 1. Review identification

- Review ID: SV-D20-0002
- Domain: D20 — Feed Chemistry and Evaluation
- Reference: REF-0001
- Equation: EQ-D20-0004
- Function: FN-D20-0004 (`anscipy.feeds.proximate.crude_protein`)
- Validation record: VAL-D20-0004
- Review date: 2026-12-06
- Package version: 0.1.0.dev0
- Baseline commit: `5eb18d9a4b543aeba5504098de7ade0ff7ad41d1`
- Review type: original-source examination and computational comparison
- Independent expert review: pending

## 2. Bibliographic identification

FAO. 2011. *Quality assurance for animal feed analysis laboratories*. FAO Animal Production and Health Manual No. 14. Rome. ISBN 978-92-5-107050-5.

Source: https://www.fao.org/4/i2441e/i2441e00.pdf

## 3. Source acquisition and provenance

The previously acquired reference is retained privately at `references/private/REF-0001_FAO_2011_Feed_Analysis_Laboratories.pdf`. The acquisition record reports a size of 1,089,900 bytes and SHA-256 `686C9CBBD357915043D2866F8620665B2086FF8F921383E6BAC18D9BA0F67946`. The uploaded copy examined has the same reported size; independent checksum equivalence and publisher authentication have not been established. Redistribution permission has not been obtained. The PDF remains excluded from Git and distributions.

## 4. Confirmed source locations

| Method | Printed pages | PDF pages | Calculation |
|---|---|---|---|
| Kjeldahl | 90–93 | 102–105 | Printed 92 / PDF 104, section 7 |
| Combustion | 93–95 | 105–107 | Printed 94 / PDF 106, section 7 |

Both sections were examined. The review concerns the nitrogen-to-protein conversion, not verification of every laboratory procedure in these sections.

## 5. Scientific principle

Both methods estimate crude protein by multiplying measured nitrogen concentration by a selected conversion factor. Kjeldahl uses chemical digestion, distillation and titration to estimate nitrogen. Combustion uses instrumental nitrogen determination following combustion and reduction. The conversion is mathematically identical for the same nitrogen input and factor, but measured nitrogen may differ between methods (combustion remark 9.4, printed page 95).

## 6. Equation and variables

`CP_percent = nitrogen_percent * conversion_factor`

Nitrogen is a mass percentage, the factor is dimensionless, and the result is a crude protein equivalent percentage on the same reporting basis. The source directly states this equation in both calculation sections.

## 7. Conversion factors

| Material | Factor | Implied protein nitrogen (%) |
|---|---:|---:|
| Conventional feeds and forages | 6.25 | 16.00 |
| Wheat grains | 5.70 | 17.54 |
| Milk and milk products | 6.38 | 15.67 |

The factors are stated on printed pages 92 and 94. The implied nitrogen percentages are derived as 100 divided by the factor, not independently measured values. The source explains factor variability in remark 9.3 of each method. A factor must be selected for the relevant material and analytical convention; the software does not select it automatically.

## 8. Applicability and assumptions

The source addresses feed nitrogen analysis and identifies material-specific factors. The arithmetic is not species dependent. Application to other nitrogen-containing materials requires an appropriate measured nitrogen value and conversion factor. All input and output concentrations must retain the same reporting basis. The function does not convert between as-fed and dry-matter bases.

## 9. Methodological boundaries

The Kjeldahl nitrogen calculation on printed page 91 and the combustion instrument calibration described on pages 94–95 are outside the implemented function. No claim is made that AnSciPy performs or validates either complete analytical method. The function accepts nitrogen already determined by an appropriate method.

## 10. Scientific limitations

Non-protein nitrogen can contribute to measured nitrogen. Consequently crude protein equivalent is not necessarily true protein mass and can exceed 100% for nitrogen-rich materials. This is a scientific interpretation of the equation, not a claim that the reviewed FAO sections explicitly discuss urea. The calculation does not establish amino acid composition, digestibility, protein quality, or laboratory measurement uncertainty. Method-dependent nitrogen recovery and calibration can affect results.

## 11. Precision and quality control

The manual's general analytical reporting guidance on printed page 83 specifies one decimal place. The software retains floating-point computational precision; laboratory reporting should follow the applicable method and reporting requirements. The method-specific repeatability guidance on printed pages 92 and 95 concerns parallel laboratory determinations, not floating-point test tolerances. The synthetic absolute tolerance of 1e-10 is not a laboratory accuracy specification.

## 12. Implementation comparison

The inspected function validates nitrogen as a finite percentage in [0, 100], validates a finite positive conversion factor (default 6.25), multiplies the two values and validates the finite result. It deliberately does not cap the output at 100%. This agrees with the conversion equation. The software's numerical input constraints are implementation safeguards, not a claim that every permitted input represents a realistic feed sample. No computational change is required.

## 13. Registry comparison

EQ-D20-0004 has the correct expression, inputs, default factor and uncapped nonnegative output. FN-D20-0004 links to the correct equation and function. VAL-D20-0004 is classified as a passed synthetic analytical benchmark. Formal source evidence and precise locators are to be registered after this review. Existing implementation and analytical benchmark statuses should remain unchanged.

## 14. Analytical benchmark comparison

| Case | Nitrogen (%) | Factor | Expected (%) |
|---|---:|---:|---:|
| general_feed | 3.2 | 6.25 | 20.0 |
| zero_nitrogen | 0 | 6.25 | 0.0 |
| wheat_grain | 2 | 5.70 | 11.4 |
| milk_protein | 0.5 | 6.38 | 3.19 |
| urea_protein_equivalent | 46.6 | 6.25 | 291.25 |
| soybean_meal_example | 7.04 | 6.25 | 44.0 |

All six expected values agree arithmetically. These cases are synthetic and do not establish measured composition of named materials.

## 15. Software test evidence

The maintainer's terminal output on 2026-12-06 reports 38 dedicated crude protein tests passed in 2.18 seconds. Tests cover default and custom factors, invalid ranges and types, non-finite results, linearity and equivalents exceeding 100%. This is baseline evidence, not a new full regression run.

## 16. Discrepancies

| ID | Finding | Action |
|---|---|---|
| DISC-D20-0005 | Formal source evidence pending | Register both calculation locators |
| DISC-D20-0006 | Method differences not explicit | Document nitrogen method dependence |
| DISC-D20-0007 | Alternative factor source context incomplete | Expand function documentation |
| DISC-D20-0008 | Reporting precision distinction incomplete | Document computational versus laboratory precision |

No mathematical discrepancy was identified.


## 17. Corrective actions and registration

All four identified corrective actions have been implemented.

- Registered the Kjeldahl and combustion calculation sections
  under REF-0001.
- Retained the partially reviewed reference status.
- Registered two direct-equation evidence records for
  EQ-D20-0004 under SV-D20-0002.
- Updated the scientific assumptions, limitations and
  Python function documentation.
- Confirmed that the Python computational structure
  remains unchanged.
- Preserved the synthetic analytical benchmark classification.
- Updated the scientific reference acquisition history.
- Synchronised the master scientific workbook.

Post-modification verification results on 2026-12-06:

| Verification activity | Result |
|---|---|
| Scientific registry validation | Passed |
| Dedicated crude protein tests | 38 passed |
| Registered analytical benchmarks | 114 passed |
| Documentation tests | 29 passed |
| Ruff linting | Passed |
| Ruff formatting | Passed |
| Scientific evidence audit | Passed |
| Workbook reconciliation | Passed |
| Workbook worksheet preservation | 18 unmanaged worksheets preserved |

The complete regression suite was not rerun during this
documentation-focused milestone.

Four of the 24 registered scientific equations are now
source verified, representing 16.67% of the current
equation registry.


## 18. Independent validation opportunities

Future work should use traceable published or laboratory nitrogen and crude protein data with identified method, material, conversion factor, reporting basis and uncertainty. Independent comparison of analytical methods and expert review remain outstanding. No new experimental data were acquired in this review.


## 19. Review conclusion

The reviewed source equations and existing computational
implementation agree.

EQ-D20-0004 has been formally classified as source_verified
under scientific review SV-D20-0002.

The nitrogen-to-crude-protein conversion equation is supported
by both the Kjeldahl and combustion calculation sections
of REF-0001.

No computational modification was required.

This scientific decision is limited to the conversion
equation and its documented assumptions. It does not
establish independent experimental accuracy, expert approval
or verification of the complete laboratory analytical methods.

Independent numerical validation, experimental validation
and expert review remain outstanding.

