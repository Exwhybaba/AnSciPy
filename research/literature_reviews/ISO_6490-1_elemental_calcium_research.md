# ISO 6490-1:1985 elemental-calcium titrimetric method

**Review date:** 2026-12-19
**Implementation:** Separate calculation and duplicate repeatability utilities are implemented in `anscipy.laboratory.iso_6490`.
**Laboratory method:** Not implemented in software.
**Source status:** Full four-page PDF supplied by the maintainer was examined. It bears an iTeh preview watermark; authenticity and redistribution permission are not established.

## Source identity and limits

The supplied PDF identifies itself as ISO 6490/1-1985 (E), *Animal feeding stuffs — Determination of calcium content — Part 1: Titrimetric method*, first edition dated 1985-11-01. It contains four PDF pages: cover, foreword, and the two technical pages (printed pages 1 and 2). Its SHA-256 is `5086F882D54F5909FF69F8BFA9E19460C17F822BFE802997E90FB9DB098BC5FE`; file size is 615,500 bytes. The first technical page is consistent with the public ISO catalogue and preview, but the supplied complete scan carries a third-party preview watermark. This review records what the file says; it does not authenticate the copy as a controlled publication.

The ISO catalogue lists the 1985 edition as current following review. The method's stated scope is animal feeding stuffs with calcium greater than 1 g/kg. Its principle is ashing, acid dissolution, calcium oxalate precipitation, dissolution of that precipitate in sulfuric acid, then permanganate titration of the oxalic acid. This is a chemical method summary, not a claim that AnSciPy performs the assay or that a laboratory is compliant with ISO.

## Requirements observed in the supplied copy

The following is a concise paraphrase of the supplied pages, not a replacement for the standard.

### Reagents and apparatus

The listed reagents are hydrochloric acid about 30% by mass (relative density at 20 °C about 1.15); concentrated nitric acid (relative density about 1.40); sulfuric acid about 20% by mass (relative density about 1.13); ammonia solution about 33% by mass (relative density about 0.89); cold saturated ammonium oxalate; citric acid monohydrate 300 g/L; ammonium chloride 50 g/L; bromocresol green 0.4 g/L; and standard volumetric potassium permanganate with `c(1/5 KMnO4) = 0.1 mol/L`. Reagents are to be analytical quality, and water is distilled or of equivalent purity.

Equipment includes a ventilated muffle furnace capable of 550 ± 20 °C, a platinum/silica/porcelain incineration dish, a P16 sintered-glass filter crucible, boiling-water bath, 250 mL beakers and volumetric flask, analytical balance, and ordinary laboratory apparatus. Confirm reagent preparation, apparatus tolerances and local safety procedures from an authorised copy before using the wet method.

### Procedure, result and reporting

The copy specifies a test portion of about 5 g weighed to 1 mg, with a larger portion if needed. The portion is ashed at 550 ± 20 °C, normally for about four hours; nitric acid treatment and additional ashing are described when black organic residue remains. The ash is treated with hydrochloric acid, water and nitric acid, boiled for 30 minutes, cooled, made to 250 mL, mixed and filtered. An aliquot expected to contain 10–40 mg calcium is transferred for precipitation. Citric acid and ammonium chloride are added; the mixture is diluted, brought to boiling, treated with indicator and warm ammonium oxalate, and slowly neutralised with ammonia to pH 4.4–4.6. Calcium oxalate is allowed to settle on a boiling-water bath, filtered through the sintered crucible, and washed until the wash water has no chloride indication. The precipitate is dissolved in sulfuric acid at 70–80 °C and titrated hot with the standard permanganate solution to a pink endpoint persisting for one minute.

Two determinations are made on portions from the same test sample. The reported result is their arithmetic mean only if the repeatability criterion is met, and is rounded to the nearest 1 g/kg. The test report identifies the method and sample, gives the result, and notes departures/optional conditions and circumstances that may have affected it. The software checks the numeric repeatability rule; it cannot establish the analyst, timing, sampling or procedural conditions.

## Calculation and independent derivation

The supplied copy's clause 8.1 gives the calcium result in g/kg using:

`X = (20.04 × V × c / m) × (250 / V')`

Here `V` is permanganate titre in mL, `c` is the exact standard-solution concentration in mol/L using the `c(1/5 KMnO4)` convention, `m` is test portion mass in g, and `V'` is aliquot volume in mL. The 250 mL term is the prepared test-solution volume. An aliquot represents the fraction `V'/250` of the complete test solution, so its result is scaled by `250/V'`.

Independent stoichiometric derivation: permanganate oxidation of oxalate has a 2:5 permanganate-to-oxalate mole ratio. One mole calcium oxalate supplies one mole oxalate and therefore corresponds to two equivalents of calcium charge. Calcium's equivalent mass is `40.078 / 2 = 20.039 g/equivalent`, rounded in the standard equation to 20.04. A titre `V` mL at equivalent concentration `c` mol/L contains `V*c/1000` equivalents; multiplying by 20.04 gives grams of calcium in the aliquot. Scale by `250/V'` to the full test solution and by `1000/m` to express grams calcium per kilogram sample; the two factors of 1000 cancel, yielding the stated formula.

Dimensional check: `(g/equivalent) × (equivalent/L) × (mL × L/1000 mL)` gives grams calcium in the aliquot; `250 mL / V' mL` is dimensionless; converting grams calcium per `m` grams sample to g/kg contributes the factor `1000 g-sample/kg`, which cancels the mL-to-L factor. The result is g/kg.

The notation is consequential: `c(1/5 KMnO4)` is equivalent concentration, five times the molecular molarity of KMnO4. For example, `0.100 mol/L` by this convention corresponds to `0.0200 mol/L` molecular KMnO4. Passing 0.0200 to the API would understate the result fivefold. The API names and documents this convention explicitly.

Independent hand-calculated examples, also encoded in tests:

| V (mL) | c(1/5 KMnO4) (mol/L) | m (g) | V' (mL) | Ca (g/kg) |
|---:|---:|---:|---:|---:|
| 10.00 | 0.1000 | 5.00 | 25.0 | 40.08 |
| 20.00 | 0.1000 | 2.50 | 50.0 | 80.16 |
| 7.99 | 0.1000 | 1.00 | 10.0 | 400.299 |

These are arithmetic examples only, not analytical measurements, recovery evidence, proficiency results or laboratory validation.

## Mineral samples, limestone and interferences

Clause 9.2 says that if the sample consists exclusively of mineral substances it may be dissolved in hydrochloric acid without ashing. It separately describes carbonate fusion for acid-difficult products such as aluminocalcium phosphates: mix with five times the test portion mass of a 1:1 potassium/sodium carbonate mixture in platinum, fuse, cool and dissolve in hydrochloric acid. Clause 9.3 calls for a second calcium oxalate precipitation if magnesium is likely to exceed calcium or if there is doubt.

| Material | Interpretation and boundary |
|---|---|
| Limestone / feed-grade calcium carbonate | The mineral-only acid route may be considered only when the portion is exclusively mineral and the method's dissolution and separation are suitable. It reports elemental calcium by titration; it does not certify calcium carbonate purity or prove recovery for a particular limestone. |
| Mineral mixture or premix | Mineral ingredients may meet the mineral-only condition, but a premix with organic carriers does not automatically do so. Interfering constituents and magnesium must be considered; the clause 9.3 second precipitation may apply. |
| Acid-difficult phosphate material | The copy names aluminocalcium phosphates as an example for the carbonate-fusion option. A laboratory must establish whether that route is appropriate for its material and follow the full method. |
| Mixed feed | The ordinary ashing route applies in the described method; matrix performance still requires laboratory method verification. |

No blanket limestone or feed-grade CaCO3 validation is claimed. The existing calcimeter function reports carbonate as CaCO3 equivalent; it is scientifically distinct and remains unchanged. This ISO calculation reports elemental calcium only.

## Software boundary and evidence status

The separate `iso_6490` module implements only (1) the single-titration equation from measured titre, equivalent permanganate concentration, test mass and aliquot volume, and (2) duplicate mean/repeatability evaluation. It returns no reportable rounded result when repeatability fails. It does not choose the ash or mineral-only preparation, enforce the 10–40 mg aliquot target, perform the second precipitation, or execute any laboratory operation. A valid numeric result does not establish method scope, analytical validity or suitability for limestone.

The formula and procedural summaries were checked in the complete text extracted from the maintainer-supplied PDF. Because the copy is watermarked and not independently authenticated, source verification remains pending controlled-source provenance review. The existing equation/function registries, generated applicability matrix and their tests were left unchanged; the new API is documented in its module and this research record. Synthetic tests and hand calculations validate software arithmetic only. No experimental/laboratory validation, interlaboratory study, expert review, ISO certification or regulatory endorsement is claimed.

## Sources and traceability

- ISO, [ISO 6490-1:1985 catalogue](https://www.iso.org/standard/12861.html).
- SIST, [public preview of ISO 6490-1:1985](https://preview.sist.si/sist-preview/12861/11204f1061f544b0ba61644e38fddf4a/ISO-6490-1-1985.pdf), which exposes the first technical page.
- Complete four-page PDF supplied by maintainer, local path `C:\Users\HomePC\Downloads\ISO-6490-1-1985.pdf`, SHA-256 above; provenance and redistribution permission not assessed.
- Detailed equation review: `research/validation/equation_reviews/ISO-6490-1_calcium_titrimetric_calculation.md`.
