# AnSciPy Scientific Reference Acquisition Register

## 1. Document Information

| Attribute | Value |
|---|---|
| Project | AnSciPy |
| Document identifier | ANSCIPY-RAR-001 |
| Version | 1.0.0 |
| Date established | 4 December 2026 |
| Development phase | Phase 9 |
| Document status | Active internal research register |

## 2. Purpose

This register tracks the acquisition, accessibility, examination and redistribution assessment of scientific publications supporting AnSciPy computational methods.

Registration of a publication does not establish that its original content has been examined.

## 3. Reference Acquisition Status

| Reference ID | Publication | Acquisition | Source review | Redistribution |
|---|---|---|---|---|
| REF-0001 | FAO Feed Analysis Laboratories | Acquired | Partially reviewed | Permission required |
| REF-0002 | FAO Nutrition of Fish and Crustaceans | Publicly accessible source examined | Partially reviewed | Not assessed |
| REF-0003 | A Guide to the Principles of Animal Nutrition | Publicly accessible source examined | Partially reviewed | Not assessed |
| REF-0004 | How's Your Forage Quality This Year? | Publicly accessible source examined | Partially reviewed | Not assessed |
| REF-0005 | Determining Forage Dry Matter | Pending | Pending | Not assessed |
| REF-0006 | Van Soest et al. (1991) | Pending | Pending | Not assessed |
| REF-0007 | Nutritional Ecology of the Ruminant | Pending | Pending | Not assessed |
| REF-0008 | Mertens (2002) | Pending | Pending | Not assessed |
| REF-0009 | Nutrient Requirements of Dairy Cattle | Publicly accessible source examined | Partially reviewed | Not assessed |

## 4. Acquisition Priorities

### Priority 1: Laboratory analytical methodology

- REF-0001

### Priority 2: Proximate analysis and carbohydrate estimation

- REF-0002
- REF-0003

### Priority 3: Nutrient reporting basis and feed mass conversions

- REF-0004
- REF-0005

### Priority 4: Detergent fibre analytical methodology

- REF-0006
- REF-0007
- REF-0008

### Priority 5: Non-fibre carbohydrate estimation

- REF-0009

## 5. Acquisition Classification

| Status | Meaning |
|---|---|
| Pending | Acquisition has not been documented |
| Acquired | Relevant original content has been obtained |
| Partial access | Only part of the required content is accessible |
| Restricted access | Access requires authorisation or subscription |
| Unavailable | Required content could not be obtained |

## 6. Source Review Classification

| Status | Meaning |
|---|---|
| Pending | Original content has not been adequately examined |
| In progress | Examination is underway |
| Partially reviewed | Some required evidence has been examined |
| Completed | Defined source review scope has been completed |
| Revision required | Identified discrepancies require further investigation |

Completion of a source review does not automatically establish verification of every associated equation.

## 7. Publication Storage

Original publications requiring redistribution assessment should be stored in:

`references/private/`

This directory is excluded from Git tracking.

Publicly distributable research summaries must be independently written and appropriately referenced.

## 8. Acquisition History

| Date | Reference ID | Activity | Outcome |
|---|---|---|---|
| 2026-12-04 | REF-0001 to REF-0009 | Established acquisition register | Acquisition and source reviews pending |
| 2026-12-04 | REF-0001 | Original publication acquired and checksum verified | Acquisition completed |
| 2026-12-04 | REF-0001 | Dry matter and moisture methodology examined | Partial source review completed |
| 2026-12-06 | REF-0001 | Original-source examination of Kjeldahl and combustion crude protein calculations | EQ-D20-0004 source verified under SV-D20-0002 |
| 2026-12-17 | REF-0001 | Original-source examination of ash, organic matter, ether extract and crude fibre calculations | EQ-D20-0005–EQ-D20-0011 source verified under SV-D20-0003 |
| 2026-12-17 | REF-0002 to REF-0004 | Original-source examination of NFE, proximate carbohydrate and nutrient dry matter basis relationships | EQ-D20-0012–EQ-D20-0018 source verified under SV-D20-0004 |
| 2026-12-17 | REF-0001 | Original-source examination of NDF, ADF, ADL and detergent fibre difference relationships | EQ-D20-0019–EQ-D20-0023 source verified under SV-D20-0005 |
| 2026-12-17 | REF-0009 | Examined Chapter 2, printed page 14, Equation 2-4a in the official online reader | EQ-D20-0024 composition residual source verified by mathematical derivation under SV-D20-0006; digestibility and processing adjustments are outside the function |

### 8.1 REF-0001 Acquisition Details

| Attribute | Value |
|---|---|
| Reference identifier | REF-0001 |
| Acquisition date | 2026-12-04 |
| Publisher | FAO |
| Publication year | 2011 |
| Manual number | 14 |
| ISBN | 978-92-5-107050-5 |
| ISSN | 1810-1119 |
| PDF pages | 193 |
| File size | 1089900 bytes |
| Acquisition status | Acquired |
| Publication identity | Confirmed |
| Local file integrity | Confirmed |
| Source review | Partially reviewed |
| Redistribution permission | Not obtained |



#### Crude Protein Scientific Review

- Review identifier: SV-D20-0002
- Review date: 2026-12-06
- Equation identifier: EQ-D20-0004
- Function identifier: FN-D20-0004
- Validation identifier: VAL-D20-0004
- Baseline commit: 5eb18d9
- Kjeldahl source pages: printed pages 90-93
- Kjeldahl calculation: printed page 92, Section 7
- Kjeldahl PDF pages: 102-105
- Combustion source pages: printed pages 93-95
- Combustion calculation: printed page 94, Section 7
- Combustion PDF pages: 105-107
- Evidence type: direct equation
- Scientific decision: source verified
- Computational changes required: none
- Dedicated crude protein tests: 38 passed
- Registered analytical benchmark tests: 114 passed
- Documentation tests: 29 passed

Review document:

`research/validation/equation_reviews/REF-0001_crude_protein.md`

Both analytical methods support the same nitrogen-to-crude-protein
conversion equation. The conventional conversion factor of 6.25
and alternative factors of 5.70 for wheat grains and 6.38 for milk
and milk products were confirmed.

The existing computational implementation agrees with the source
equation. Scientific documentation was expanded without changing
the computational logic.

The reference remains partially reviewed. Independent experimental
validation and expert review remain outstanding.


**Original source URL:**

https://www.fao.org/4/i2441e/i2441e00.pdf

**Local storage:**

`references/private/REF-0001_FAO_2011_Feed_Analysis_Laboratories.pdf`

**SHA-256 checksum:**

`686c9cbbd357915043d2866f8620665b2086ff8f921383e6bac18d9ba0f67946`

**Scientific evidence examined:**

- Printed pages 83-85.
- PDF pages 95-97.
- Gravimetric dry matter determination.
- Apparent moisture calculation.
- Laboratory dish measurements.
- Method applicability and limitations.

**Associated equation review:**

`research/validation/equation_reviews/REF-0001_dry_matter_and_moisture.md`

**Equations examined:**

- EQ-D20-0001
- EQ-D20-0002
- EQ-D20-0003

**Redistribution assessment:**

The publication is copyrighted by FAO.
Redistribution permission has not been obtained.
The original PDF must remain outside Git tracking
and publicly distributed software packages.

**Outstanding work:**

The remaining analytical methods associated with
REF-0001 require original-source examination.

### 2026-12-19 — Commission Implementing Regulation (EU) 2025/782

EUR-Lex's official text was examined for Annex Part P, sections 1, 2, 5, 6
and 7. The scope, calcimeter principle, matched sample/control conditions,
and carbonate-as-CaCO3-equivalent equation were recorded in REF-0012 and
review SV-D02-0002. The equation supports a software calculation from
measured gas volumes only; no laboratory or independent analytical validation
is claimed. See
`research/validation/equation_reviews/EU-2025-782_carbonate_equivalent.md`.

The public ISO 6490-1:1985 catalogue page was also reviewed for current status,
scope and principle. Its public abstract did not expose the titration
calculation, so no elemental-calcium assay was implemented from it. Full
method access remains necessary before selecting and implementing that route.

## 9. Scientific Integrity

Publication identity, accessibility, source verification and redistribution permission represent distinct assessments.

No reference or equation verification status may be upgraded solely because a publication has been downloaded.

The authoritative scientific reference identifiers remain defined in `registry/references.yaml`.

## 10. Maintenance

This register must be updated following each documented acquisition or source review activity.

Any discrepancies between this register and the machine-readable scientific registry must be investigated and reconciled.

### 2026-12-19 — Maintainer-supplied complete ISO 6490-1:1985 PDF

The maintainer supplied a four-page PDF copy of ISO 6490-1:1985, including
both technical pages. The file identifies the standard and carries an iTeh
preview watermark. Its SHA-256 is
`5086F882D54F5909FF69F8BFA9E19460C17F822BFE802997E90FB9DB098BC5FE`.
Clauses 1-10 were examined and paraphrased in
`research/literature_reviews/ISO_6490-1_elemental_calcium_research.md` and
`research/validation/equation_reviews/ISO-6490-1_calcium_titrimetric_calculation.md`.
The single-titration equation and duplicate numeric criterion have separate
calculator functions. Source verification remains pending because the supplied
copy's provenance and redistribution permission have not been authenticated.
No laboratory procedure or method validation is claimed.

### 2026-12-19 — Maintainer-supplied ISO 14902:2001 PDF and text extraction

The maintainer supplied a text extraction and PDF copy of ISO 14902:2001
covering the trypsin inhibitor assay for soya products. The PDF was inspected
directly for clauses 9.4, 10.1, and 10.2 and the Annex A dilution term. The
working-solution absorbance check, inhibition calculation, and TIA calculation
are recorded in `research/validation/equation_reviews/ISO-14902_trypsin.md`.
The reference is partially reviewed; the supplied copy's provenance and
redistribution permission are not verified. No assay procedure or laboratory
validation is claimed.
