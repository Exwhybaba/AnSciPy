# Changelog

All notable changes to AnSciPy will be documented in this file.

## [Unreleased]

### Added

- Versioned applicability and evidence metadata for all 26 registered equations,
  with source verification kept separate from independent numerical, laboratory,
  experimental and expert-review evidence.
- A registry-generated Markdown applicability matrix, a formal JSON Schema,
  documentation, and validator checks for evidence classification and schema version.
- Species and production scope qualifiers that preserve analytical calculations
  without implying universal nutritional applicability.
- Continuous integration for Python 3.11 and 3.13 on Windows and Ubuntu,
  including registry, generated-document, test, and package checks.
- Added tests for applicability metadata validation and matrix generator commands.
- Corrected README validation statements and recorded current source-distribution
  regression results.
- Added an experimental, unit-aware elemental calcium digest mass-balance
  calculation with blank, dilution and reporting-basis inputs.
- Added explicit specification assessment with point-comparison and
  uncertainty guard-band rules, plus a staged laboratory/QC roadmap.
- Documented recognized calcium feed-method references and clearly separated
  calculator software tests from method and laboratory validation.
- Cross-checked the calcium digest mass-balance structure against ISO 27085:2009
  clause 10.4. Recorded that the edition is withdrawn and unsuitable as a current
  method recommendation; the source check supports arithmetic only.
- Added a calcimeter calculation for feed carbonate content expressed as CaCO3
  equivalent, based on EU Regulation 2025/782 Part P, with explicit scope limits,
  source review, registry entries, and synthetic software checks. This is not an
  elemental-calcium result or a laboratory method implementation.
- Recorded that an elemental-calcium titration remains pending access to the
  selected method's controlled full text and calculation details.
- Added ISO 14902 post-measurement trypsin inhibition percentage, TIA in mg/g,
  and a working-solution absorbance check for soya-product assays. The supplied
  PDF resolved the calculation equation; assay and matrix validation remain
  unverified.

- Initial project architecture.
- Scientific knowledge framework covering 30 domains.
- Preliminary international curriculum comparison.
- Python package configuration using setuptools.
- Foundational core, feeds, nutrition and production modules.
- Editable installation support.
- Package infrastructure tests.
- Ruff linting and formatting configuration.
- BSD 3-Clause licence.
- Academic citation metadata.
- Initial contribution guidelines.
- Community code of conduct.
- Shared scientific measurement system using Pint.
- Custom scientific exception hierarchy.
- Scalar scientific input validation.
- Referenced physical constants and conversion factors.
- Scientific measurement and concentration conversions.
- Automated boundary and round-trip conversion tests.
- Statement and branch coverage reporting.
- Initial feed proximate analysis module.
- Dry matter percentage calculation.
- Apparent moisture percentage calculation.
- Dry matter calculation from laboratory dish measurements.
- Registry-driven scientific benchmark testing.
- Feed analysis boundary and mass balance tests.
- Executable scientific documentation examples.
- Crude protein estimation from measured nitrogen content.
- Configurable nitrogen-to-protein conversion factors.
- Support for crude protein equivalents exceeding 100%.
- Crude protein scientific equation and reference specifications.
- Six registered crude protein analytical benchmarks.
- Crude protein boundary and numerical overflow tests.
- Gravimetric ether extract calculation.
- Ether extract calculation from laboratory flask measurements.
- Ash-corrected crude fibre calculation.
- Crude fibre calculation from crucible measurements.
- Scientific specifications for ether extract and crude fibre.
- Sixteen registered analytical benchmarks.
- Fibre residue and extraction mass validation.
- Laboratory tare and measurement scale invariance tests.
- Nitrogen-free extract estimation by difference.
- Total carbohydrate estimation by difference.
- Shared composition difference calculation helper.
- Floating-point tolerance for composition boundaries.
- Two additional scientific references.
- Scientific specifications for carbohydrate estimation.
- Ten registered analytical benchmarks.
- Proximate composition mass balance tests.
- Carbohydrate and organic matter identity tests.
- Reporting basis consistency tests.
- Validation of inconsistent proximate compositions.
- Dedicated nutrient basis conversion module.
- As-fed to dry matter concentration conversion.
- Dry matter to as-fed concentration conversion.
- General nutrient reporting basis conversion.
- Dry matter and as-fed mass calculations.
- Five scientific equation and function specifications.
- Twenty-five synthetic analytical benchmarks.
- Nutrient concentration round-trip tests.
- Feed mass conservation tests.
- Constituent conservation tests.
- Numerical overflow and boundary tests.
- Strict detection of unmapped benchmark functions.
- Nutrient basis conversion documentation and examples.

- Added a dedicated detergent fibre analysis module.
- Added neutral detergent fibre (NDF) calculations.
- Added acid detergent fibre (ADF) calculations.
- Added acid detergent lignin (ADL) calculations.
- Added hemicellulose and cellulose estimation by difference.
- Added protein-corrected non-fibre carbohydrate estimation.
- Registered four additional scientific references.
- Registered six detergent fibre scientific equations.
- Registered six scientific function specifications.
- Added 30 synthetic analytical benchmark cases.
- Added 232 dedicated detergent fibre tests.
- Added fibre fraction consistency and composition balance tests.
- Added integration tests for nutrient reporting basis conversions.
- Added detergent fibre scientific literature review documentation.
- Added integrated detergent fibre examples to the README.
- Achieved 882 passing automated tests with 100% statement
  and branch coverage.
- Added a dedicated integrated proximate composition module.
- Added the immutable ProximateComposition data structure.
- Added the proximate_analysis public computational interface.
- Added integrated moisture, organic matter, nitrogen-free
  extract and total carbohydrate calculations.
- Added proximate composition mass balance verification.
- Added relative floating-point composition tolerance.
- Added integrated as-fed and dry matter basis conversions.
- Added preservation of original sample dry matter metadata.
- Added structured dictionary export for composition results.
- Added 292 dedicated proximate composition tests.
- Registered the integrated proximate analysis function.
- Added six structured synthetic analytical benchmarks.
- Extended the scientific registry to support structured
  computational results and multiple equation relationships.
- Added 156 dedicated scientific registry validator tests.
- Added 141 dedicated benchmark engine tests.
- Strengthened registry identifier and relationship validation.
- Strengthened numerical benchmark tolerance validation.
- Added structured benchmark result verification.
- Added integrated proximate analysis literature review
  documentation and executable examples.
- Reconciled the master Excel scientific knowledge registry
  with the authoritative YAML registries.
- Achieved 1,477 passing automated tests and 29 passing
  documentation tests.
- Achieved 100% statement and branch coverage across the
  AnSciPy package and scientific registry validator.
- Added source distribution manifest for scientific
  registries, research documentation, automated tests
  and registry validation infrastructure.

### Changed

- Established the YAML registries as the authoritative
  structured scientific knowledge source.
- Updated the Excel master registry to serve as a
  complementary research and planning resource.
- Distinguished computational verification from original
  scientific source verification and independent validation.
- Updated all nine scientific reference verification
  statuses to pending_review.
- Updated all 24 scientific equation verification statuses
  to pending_review.
- Clarified detergent fibre methodology and protein
  correction assumptions.
- Updated project development statistics and scientific
  readiness documentation.
- Updated package licence metadata using an SPDX
  licence expression and explicit licence file declaration.

### Scientific verification and infrastructure (6 December 2026)

- Established scientific verification governance, a source review template and a reference acquisition register.
- Examined REF-0001 and registered three source-verified dry matter and apparent moisture equations under SV-D20-0001; the other 21 equations remain pending source verification.
- Added controlled scientific statuses and mandatory supporting evidence checks for source-verified equations, including review identifiers, reference associations and review document paths.
- Improved registry test isolation and expanded dry matter and apparent moisture documentation without changing the reviewed computational implementations.
- Implemented reference and equation workbook synchronisation with dry-run mode, candidate verification, backups and worksheet cell-value preservation checks.
- Added 60 workbook synchronisation tests and reconciled workbook scientific records and metadata.
- Increased the regression suite from 1,477 to 1,716 passing tests; all 29 documentation tests passed. Measured coverage reached 100% across 820 statements and 334 branches.
- Included supporting scientific review documents and workbook maintenance scripts in the source distribution while excluding private publications and the master workbook.
- Verified the distribution build, Twine checks, 19 required source resources, extracted registry validation and 60 extracted workbook tests, and isolated wheel installation and smoke tests.
- Independent experimental validation and independent expert review remain outstanding.

### Crude Protein Scientific Verification - 2026-12-06

- Completed original-source examination of the Kjeldahl
  and combustion crude protein conversion equations.
- Registered EQ-D20-0004 as source verified under
  scientific review SV-D20-0002.
- Added two direct-equation scientific evidence records.
- Expanded crude protein scientific assumptions,
  methodological limitations and API documentation.
- Confirmed that the existing computational implementation
  remains unchanged.
- Passed 38 dedicated crude protein tests, 114 registered
  analytical benchmarks and 29 documentation tests.
- Updated the scientific reference acquisition register
  and reconciled the master scientific workbook.
- Increased source verification progress to four of
  24 registered equations (16.67%).
- Independent experimental validation and expert review
  remain outstanding.

### Feed Ash, Organic Matter, Ether Extract and Crude Fibre Verification - 2026-12-17

- Examined the acquired FAO manual at the original ash, organic matter,
  ether extract and crude fibre source locations.
- Registered EQ-D20-0005 through EQ-D20-0011 as source verified under
  SV-D20-0003, distinguishing direct equations from algebraic derivations.
- Added a consolidated source review and updated the reference index
  and acquisition history.
- Confirmed the existing calculations match the examined equations;
  no computational changes were needed.
- Increased source verification progress to 11 of 24 equations (45.83%).
- Independent numerical, experimental and expert validation remain outstanding.

### Carbohydrate and Nutrient Basis Verification - 2026-12-17

- Examined the FAO NFE equation, the conventional proximate carbohydrate
  estimate, and published nutrient values reported on as-fed and dry matter bases.
- Registered EQ-D20-0012 through EQ-D20-0018 as source verified under
  SV-D20-0004, with algebraic derivations identified separately from direct equations.
- Added a review covering residual error, consistent reporting basis,
  constituent conservation and processing-loss limitations.
- Updated the reference review statuses, README and acquisition history.
- Increased source verification progress to 18 of 24 equations (75.00%).
- Workbook reconciliation and independent numerical, experimental and expert
  validation remain outstanding.

### Detergent Fibre Source Review - 2026-12-17

- Examined the acquired FAO filtration-method equations for NDF, ADF and ADL,
  plus its stated hemicellulose and cellulose difference relationships.
- Registered EQ-D20-0019 through EQ-D20-0023 as source verified under
  SV-D20-0005; no implementation changes were needed.
- Kept EQ-D20-0024 pending: its candidate NRC locator has not been confirmed
  against the original equation text.
- Increased source verification progress to 23 of 24 equations (95.83%).
- Reconciled the master workbook: two registry sheets and the overview were
  updated, and the other 18 worksheets were preserved.
- Independent numerical, experimental and expert validation remain outstanding.

### Non-Fibre Carbohydrate Source Review - 2026-12-17

- Examined NRC 2001 Chapter 2, printed page 14, Equation 2-4a in the official
  National Academies reader, using the source screenshots supplied by the maintainer.
- Verified the composition residual underlying EQ-D20-0024 by mathematical
  derivation, while documenting that NRC's truly digestible NFC equation also
  applies a 0.98 digestibility factor and a processing adjustment factor.
- Registered REF-0009 as partially reviewed for this section and updated the
  equation registry to 24 of 24 source-verified equations; no code change was needed.
- Independent numerical, laboratory, experimental and expert validation remain outstanding.

### Release Preparation - 2026-12-18

- Passed 1,778 regression tests and 29 documentation tests from a freshly
  extracted source distribution using Python 3.11.9 on Windows.
- Measured 100% statement coverage (995/995 statements) and 99% branch coverage
  across the package and scientific maintenance scripts.
- Passed Ruff lint and formatting checks, scientific registry validation and
  generated applicability matrix checks.
- After normalising generated Markdown whitespace, passed all 56 focused matrix
  tests and a clean Git whitespace check.
- Built source and wheel distributions, passed Twine metadata checks, confirmed
  inclusion of the matrix schema and generator, and excluded private PDFs and
  raw datasets from the source archive.
- Installed the wheel into an isolated target, passed API smoke checks and
  `pip check`.
- GitHub and PyPI publication remain unconfigured and have not been performed.

### Elemental calcium calculation — 2026-12-19

- Added a separate ISO 6490-1 titration calculation using the standard's
  `c(1/5 KMnO4)` equivalent-concentration convention and fixed 250 mL test
  solution factor.
- Added duplicate repeatability evaluation; a failed pair does not produce a
  rounded reportable calcium result.
- Recorded procedure, reagent, mineral-sample, magnesium-interference and
  reporting notes from the supplied full PDF. Its iTeh preview watermark means
  provenance and redistribution permission remain unverified; no new equation
  registry or matrix entries were added, preserving the existing evidence checks.
- Added independent hand-calculated software benchmarks. No wet-lab procedure,
  matrix validation, ISO compliance or laboratory performance is claimed.
