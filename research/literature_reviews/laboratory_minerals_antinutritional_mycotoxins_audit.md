# Laboratory expansion audit: magnesium, trypsin inhibitor activity, and mycotoxins

**Review date:** 2026-12-19
**Purpose:** Source audit and implementation gate; no new assay calculation is implemented by this report.
**Repository baseline:** HEAD `84772bd` (`Prepare AnSciPy pre-alpha release and scientific applicability matrix`); pre-existing working-tree changes were present and preserved. The full suite had passed at 1,845 tests immediately before this audit.

## Decision

This task spans three different analytical areas and multiple methods. The accessible primary sources establish method identity and some scope, but they do not provide controlled full analytical procedures and all calculation, calibration, interference, recovery, and precision details needed for defensible method-specific software. Therefore this review adds a research roadmap only. It does not add magnesium, trypsin-inhibitor, or mycotoxin calculations, validation records, benchmarks, or method claims.

The existing total-phosphorus calculator, `total_phosphorus_percent_from_digest`, remains a separate elemental-P mass-balance utility. It does not create a generic mineral platform. Existing calcium, calcium-carbonate-equivalent, ISO calcium titration, feed calculations, and QC utilities are outside this review and were not edited.

## Existing AnSciPy coverage

| Capability | Existing code | Boundary |
|---|---|---|
| Proximate and fibre calculations | `anscipy.feeds` | Arithmetic from masses or measured nutrient values; not laboratory procedures. |
| Calcium from measured digest concentration | `anscipy.laboratory.calcium_from_digest` | Currently registered as calcium-specific; its method cross-check is ISO 27085:2009, now withdrawn. Do not silently relabel or generalize its evidence. |
| Calcium titration calculation | `anscipy.laboratory.iso_6490_calcium_g_per_kg` | Method-specific inputs and repeatability rule, with source-provenance and applicability limits already documented in its research review. |
| Carbonate equivalent | `anscipy.laboratory.carbonate_equivalent_from_calcimeter` | EU calcimeter calculation reporting carbonate as CaCO3 equivalent, not elemental Ca. |
| Total phosphorus | `anscipy.laboratory.total_phosphorus_percent_from_digest` | EU photometric-method mass-balance derivation from calibration concentration; no calibration fitting or digestion. |
| Specification assessment | `anscipy.qc.assess_specification` | Compares a supplied result with supplied limits and a chosen decision rule; it does not set limits or validate assays. |

The existing calcium digest function mathematically resembles a generic concentration-volume-mass balance, but its public name, registered equation, source record, assumptions, and documentation are calcium-specific. It must not be treated as a source-verified magnesium or contaminant method without a separate review and clearly scoped API/evidence.

## A. Magnesium

### Source audit

ISO 27085:2009, *Animal feeding stuffs — Determination of calcium, sodium, phosphorus, magnesium, potassium, iron, zinc, copper, manganese, cobalt, molybdenum, arsenic, lead and cadmium by ICP-AES*, includes magnesium in feed. The official ISO catalogue now marks the edition **withdrawn**. Its abstract says detection limits depend on matrix and instrument, the method is not applicable to low concentrations, and the LOQ is 3 mg/kg or lower. A withdrawn method may remain relevant historically or where locally adopted, but this review does not recommend it as a current default.

ISO 6869:2000, *Animal feeding stuffs — Determination of the contents of calcium, copper, iron, magnesium, manganese, potassium, sodium and zinc — Method using atomic absorption spectrometry*, is published and was confirmed in 2022. It is a current, directly relevant source lead for magnesium. The full controlled text was not examined, so no ISO 6869 preparation, calibration, equation, interference, or precision requirement is verified here.

### Applicability status

ISO 6869's public catalogue identifies animal feeding stuffs generally but does not, in the reviewed abstract, give a matrix-by-matrix performance claim. Complete feeds, cereals/oilseed meals, mineral ingredients and premixes therefore remain **potentially applicable but requiring full-method and laboratory verification**. Limestone is not specifically verified. AAS measurement cannot be assumed free from matrix/interference or concentration-range concerns. No magnesium oxide equivalence is an assay result; any stoichiometric conversion must be separately named and must not assert that magnesium exists as MgO in the sample.

### Gate before code

Obtain a legitimate full copy of ISO 6869:2000 and inspect the exact digestion/preparation branches, calibration and standardization, expression of results, calculations, blank/recovery handling, matrix scope, interferences, repeatability and reporting. Determine the lab's intended instrument and matrix first. Do not use withdrawn ISO 27085 as the sole current method basis. If the intended procedure is ICP rather than AAS, identify a current applicable method and review that full source independently.

## B. Trypsin inhibitor activity (TIA)

### Source audit

ISO 14902:2001, *Animal feeding stuffs — Determination of trypsin inhibitor activity of soya products*, is published and was confirmed in 2023. The ISO catalogue says it measures TIA in soya products, that TIA indicates degree of toasting, and that its detection limit is 0.5 mg/g. ISO's public sample exposes the contents, including clauses for calculation and precision, but not the full controlled method. Consequently, the requested details (including 410 nm measurement, blanks, reference absorbance, inhibition range, extraction/dilution equations, clauses 10.1–10.2, annex procedures, repeatability and reproducibility values) have **not** been verified from the complete source in this audit.

### Applicability status

The stated scope is soya products. It does not support claims for complete poultry/fish feeds, non-soy ingredients, or arbitrary mixtures without method-specific validation. A TIA result in mass-based activity units is distinct from percentage inhibition and from urease activity. No conversion between methods or reporting systems is justified from the catalogue abstract.

### Gate before code

Obtain a legitimately accessed complete ISO 14902:2001, visually examine clauses 10.1 and 10.2 and the applicable annexes, and capture the exact definitions, units, formulas, blank/reference corrections, working range, dilution calculation, precision rules, and reporting precision. Only then implement independently named outputs and tests. Do not turn absorbance inhibition into mg/g unless the source equation explicitly supports it.

## C. Mycotoxins

### Source audit

The official EU feed-control amendment 2024/771 lists EN 17194 for LC-MS/MS determination of deoxynivalenol, aflatoxin B1, fumonisins B1/B2, T-2/HT-2 toxins, zearalenone and ochratoxin A in feed materials and compound feed. This is a useful current regulatory method lead, but the listing does not disclose its complete extraction, calibration, matrix-effect, recovery-correction, LOD/LOQ, or calculation details.

ISO 17375:2006, *Animal feeding stuffs — Determination of aflatoxin B1*, is published and confirmed in 2022. Its public abstract identifies HPLC with post-column derivatization, feed with up to 50% fat, and an LOQ demonstrated better than 0.5 µg/kg at S/N 6. The public ISO browsing sample lists extraction, immunoaffinity cleanup, calibration, calculation, spiking/recovery and precision clauses, but not their complete method requirements. Its method supports AFB1 only; it does not establish total B1+B2+G1+G2, other aflatoxins, or AFM1.

The standards and EU method listing distinguish target analytes and techniques. The available source evidence is insufficient to make one generic mycotoxin calculator that silently handles screening, confirmatory methods, LC-MS/MS and immunoaffinity/HPLC results identically. No current regulatory maximum levels are encoded in this project by this audit.

### Applicability and analyte map

| Targets | Source lead | Current evidence boundary |
|---|---|---|
| Aflatoxin B1 | ISO 17375:2006; EN 17194 | Method identity and broad feed scope available; complete calculations and method performance details need full source review. |
| Aflatoxin B2, G1, G2 and total aflatoxins | No complete source reviewed here | Do not sum reported values or claim a validated total-aflatoxin method until the selected method defines analytes, reporting, censoring and recovery treatment. |
| Aflatoxin M1 | Matrix-specific dairy/milk method needed | Not established by feed methods listed above; source a method for the intended matrix. |
| DON, fumonisin B1/B2, T-2/HT-2, zearalenone, ochratoxin A | EN 17194 | Officially listed as a feed LC-MS/MS method, but exact method-specific computational details remain unreviewed. |
| Other mycotoxins | Analyte-specific method search required | No blanket coverage claim. Select by matrix, hazard and jurisdiction. |

Sampling is a central limitation: contaminants can be heterogeneously distributed, and analysis of a nonrepresentative test sample cannot be rescued by accurate arithmetic. ISO 6497 explicitly excludes microbiological sampling; it is not a substitute for a mycotoxin-specific lot sampling plan. The selected analytical method and applicable regulatory sampling rules must govern.

### Gate before code

Choose one analyte and one intended measurement pathway (screening or confirmatory) first. Obtain the complete relevant EN/ISO/AOAC method under legitimate access. Review sample mass, extraction volume, aliquot and dilution chain, calibration model, internal standards, recovery correction policy, matrix validation, LOD/LOQ, uncertainty, precision and result reporting. Then implement only the transparent arithmetic that follows from those requirements. Regulatory compliance assessment requires the jurisdiction, product category, current limit, moisture basis, recovery/uncertainty decision rule and competent lab result; it is not equivalent to a concentration calculation.

## Future anti-nutritional-factor roadmap

These are research targets, not implemented assays. Each needs its own measurand, matrix, source, method, units and validation plan:

1. **Phytate / phytic acid and phytate phosphorus:** keep chemical analyte determination separate from phytase activity and from available phosphorus. Review extraction, hydrolysis/speciation and phosphorus reporting before any conversion.
2. **Urease activity:** method-specific activity units and substrate conditions; not interchangeable with TIA as a general heat-processing index.
3. **Tannins:** specify total versus condensed/hydrolysable tannins and the selected colorimetric/chromatographic method; method response is compound-dependent.
4. **Oxalates:** distinguish soluble from total oxalate and report extraction basis.
5. **Lectins:** specify target activity/haemagglutination system and matrix; do not infer toxin presence from a generic protein value.
6. **Glucosinolates:** target profile depends on plant material; total and individual glucosinolates require defined analytical scope.
7. **Other factors:** select based on feed ingredient, hazard evidence and intended use, not an assumed universal checklist.

ISO 30024:2024 is a potentially useful adjacent method for phytase activity, but it is not a phytate assay and explicitly says phytase activity does not predict in-vivo efficacy. A future roadmap must keep those measures separate.

## Recommended sequence

1. **Magnesium:** obtain ISO 6869:2000 full text; record laboratory instrument/matrices; then determine whether an element-specific result calculator adds value beyond a generic, properly named mass-balance utility.
2. **TIA:** obtain complete ISO 14902:2001 and verify clauses 10.1–10.2 plus Annex A/B; implement only after formula and precision evidence are transcribed and independently checked.
3. **Mycotoxin pilot:** choose AFB1 or one EN 17194 analyte and a specific screening/confirmatory route; obtain the controlled method and applicable sampling guidance before any calculation implementation.
4. **Additional antinutritional factors:** create separate source reviews one analyte/method at a time. Do not add a broad generic assay framework first.

## Source references

- ISO, [ISO 6869:2000 catalogue](https://www.iso.org/standard/33707.html).
- ISO, [ISO 27085:2009 catalogue and withdrawn status](https://www.iso.org/standard/51114.html).
- ISO, [ISO 14902:2001 catalogue and scope](https://www.iso.org/standard/25890.html).
- ISO, [ISO 17375:2006 catalogue and scope](https://www.iso.org/standard/38341.html); [public browsing sample/table of contents](https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A17375%3Aed-1%3Av1%3Aen).
- European Commission, [Implementing Regulation (EU) 2024/771](https://eur-lex.europa.eu/eli/reg_impl/2024/771/oj/eng), including EN 17194 listing.
- ISO, [ISO 6497:2002 sampling standard](https://www.iso.org/standard/12872.html).
- ISO, [ISO 30024:2024 phytase activity](https://www.iso.org/standard/80848.html).
