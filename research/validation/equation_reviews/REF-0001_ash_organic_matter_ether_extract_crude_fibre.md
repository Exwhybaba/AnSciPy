# Scientific source review: ash, organic matter, ether extract and crude fibre

## Review identification

- Review ID: SV-D20-0003
- Reference: REF-0001
- Equations: EQ-D20-0005–EQ-D20-0011
- Functions: FN-D20-0005–FN-D20-0011
- Review date: 2026-12-17
- Source: FAO (2011), *Quality Assurance for Animal Feed Analysis Laboratories*, FAO Animal Production and Health Manual No. 14.
- Source URL: https://www.fao.org/4/i2441e/i2441e00.pdf
- Examined copy: `references/private/REF-0001_FAO_2011_Feed_Analysis_Laboratories.pdf`

## Source locations examined

The local acquired PDF was text-extracted at the page ranges below. Printed page numbers and PDF page indices were checked directly.

| Topic | Printed page | PDF page | Evidence |
|---|---:|---:|---|
| Crude ash calculation | 86 | 98 | Section 7 gives ash as `(W3 − W1) × 100 / (W2 − W1)` and defines dish tare, dish plus sample, and dish plus ash. |
| Organic matter context | 81 | 93 | Introduction states moisture determination followed by crude ash determination results in organic matter; Table 1 places dry matter and ash/inorganic matter as complementary feed fractions. |
| Ether extract calculation | 97 | 109 | Section 7 gives crude fat as `(W3 − W2) × 100 / W1`; W1 is sample, W2 flask tare, W3 flask plus fat residue. Report whether hydrolysis was used. |
| Crude fibre calculation | 100 | 112 | Section 7 gives crude fibre as `(W2 − W3) × 100 / W1`; W2 is crucible plus dried residue, W3 crucible plus residue after incineration, W1 sample. |

## Equation comparison and decisions

| Equation | Evidence type | Comparison |
|---|---|---|
| EQ-D20-0005 | Direct equation | Removing dish tare from source numerator and denominator yields net ash mass divided by net sample mass, times 100. Matches `ash_content`. |
| EQ-D20-0006 | Mathematical derivation | Substituting the source dish and sample masses yields the registered crucible expression. Matches `ash_content_from_crucible`. |
| EQ-D20-0007 | Mathematical derivation | The introduction links moisture and ash determinations to organic matter. With dry matter and ash on the same basis, subtracting ash from dry matter gives organic matter by difference. The manual does not print this as a standalone equation. Matches `organic_matter`. |
| EQ-D20-0008 | Direct equation | Removing flask tare from source W3 and W2 yields recovered extract mass; dividing by W1 and multiplying by 100 matches `ether_extract`. |
| EQ-D20-0009 | Direct equation | Mapping W1, W2 and W3 to sample, flask tare and flask plus extract directly matches `ether_extract_from_flask`. |
| EQ-D20-0010 | Direct equation | Mapping W1 to sample mass and W2/W3 to dry residue/ash residue matches `crude_fibre`. |
| EQ-D20-0011 | Mathematical derivation | The unchanged crucible tare cancels between combined dry residue and combined ash residue. The resulting expression matches `crude_fibre_from_crucible`. |

No mathematical discrepancy requiring code changes was found. These functions calculate gravimetric results; they do not perform or validate laboratory procedures.

## Applicability and limitations

- The ash method applies to feed ingredients and feeds and explicitly excludes mineral mixtures. Ash is an operational incineration residue, not an elemental mineral profile.
- Organic matter is a difference estimate. Dry matter and ash must describe the same sample on the same basis. It is not a digestibility result.
- Ether extract depends on extraction procedure. FAO describes methods with and without prior hydrolysis, notes that hydrolysis often yields higher results, and calls for hydrolysis status to be reported. The stated scope is feeds below 20% fat; high-fat materials require specific handling.
- Crude fibre is an operational fraction from sequential acid and alkali treatment. FAO gives a method scope above 1% crude fibre and notes automatic washing procedures can yield different results. Crude fibre is not total dietary fibre, NDF or ADF.
- FAO recommends reporting results to one decimal place (printed page 83). Floating-point precision and software tolerances do not establish laboratory accuracy.
- This examination does not provide independent numerical validation, experimental validation or expert review.

## Registration

EQ-D20-0005 through EQ-D20-0011 are supported by the original source locations above and registered `source_verified`. REF-0001 remains `partially_reviewed`; this review covers only the listed equations and does not complete review of the manual.
