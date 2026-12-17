# Scientific source review: detergent fibre equations and fractions

## Review identification

- Review ID: SV-D20-0005
- Reference: REF-0001
- Equations: EQ-D20-0019–EQ-D20-0023
- Functions: FN-D20-0019–FN-D20-0023
- Review date: 2026-12-17
- Source: FAO (2011), *Quality Assurance for Animal Feed Analysis Laboratories*, FAO Animal Production and Health Manual No. 14.
- Examined copy: `references/private/REF-0001_FAO_2011_Feed_Analysis_Laboratories.pdf`
- Source URL: https://www.fao.org/4/i2441e/i2441e00.pdf

## Source locations examined

The acquired local PDF was extracted at PDF pages 113–117 and checked against its printed page labels.

| Topic | Printed page | PDF page | Source statement |
|---|---:|---:|---|
| NDF filtration method | 101–103 | 113–115 | Section 7 gives `%NDF = (W2 − W3) × 100 / W1`; W1 is sample, W2 crucible plus dried residue and W3 crucible plus residue after incineration. |
| ADF and ADL filtration methods | 103–105 | 115–117 | Section 7 gives `%ADF = (W2 − W4) × 100 / W1` and `%ADL = (W3 − W4) × 100 / W1`, with the respective drying and final incineration masses defined. |
| Fibre fraction relationships | 82 | 94 | Introduction states NDF − ADF is a measure of hemicellulose and ADF − lignin is a measure of cellulose. |

## Equation comparison and decisions

| Equation | Evidence | Comparison |
|---|---|---|
| EQ-D20-0019 | Direct equation | The source numerator is the dried-residue mass less the post-incineration residue mass. This is the net corrected residue supplied to the general gravimetric percentage function. Matches `neutral_detergent_fibre` when the appropriate residue correction has already been made. |
| EQ-D20-0020 | Direct equation | The source ADF numerator is W2 less W4, divided by original sample mass and multiplied by 100. This matches the function’s corrected-residue input contract. |
| EQ-D20-0021 | Direct equation | The source ADL numerator is W3 less W4, divided by sample mass and multiplied by 100. This is dry lignin residue less its ash residue. Matches `acid_detergent_lignin`. |
| EQ-D20-0022 | Direct relationship | FAO describes hemicellulose as the NDF minus ADF difference. Matches `hemicellulose` as an estimate by difference. |
| EQ-D20-0023 | Direct relationship | FAO describes cellulose as the ADF minus lignin difference. Matches `cellulose` as an estimate by difference. |

The registered expressions and existing function inputs agree with these source statements. No code change was identified.

## Method and interpretation limits

- The source describes filtration methods with specific chemical treatments and scopes. The calculations alone do not reproduce or validate those laboratory procedures.
- FAO’s NDF method includes an amylase treatment for remaining starch and notes the resulting fraction may be termed aNDF. It also states that alternative automatic bag-washing methods may give different results. NDF variants and residue corrections must not be treated as interchangeable without method information.
- ADF and ADL have their own sequential residues and corrections. The caller must supply residues produced by compatible methods and on the same original sample mass and reporting basis.
- Hemicellulose and cellulose are estimated by differences between operational fractions; these differences are not direct polymer assays. Analytical contamination and measurement error can affect them.
- FAO gives a scope above 1% for NDF, ADF and ADL in the described method. This does not prove all registered feed or species applications.
- This review does not provide independent numerical, experimental or expert validation.

## NFC candidate-source issue

The NRC chapter 2, page 14, Equation 2-4a locator currently associated with EQ-D20-0024 has not been verified against the original equation text in this review. It remains a candidate only, and EQ-D20-0024 remains pending review. Original source access is needed to determine whether that locator supports the registered non-digestible composition estimate or a distinct digestible NFC calculation. No evidence status has been upgraded for EQ-D20-0024.

## Registration

EQ-D20-0019 through EQ-D20-0023 are registered `source_verified` against the source locations above. REF-0001 remains partially reviewed; only the identified sections and equations have been examined.
