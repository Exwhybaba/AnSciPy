# ISO 6490-1:1985 calcium calculation and repeatability review

**Review note ID:** SV-D02-0003 (local review identifier; not promoted to registry source evidence)
**Implementation:** `anscipy.laboratory.iso_6490`
**Review date:** 2026-12-19
**Reference:** REF-0010

## Source examined

The maintainer supplied `C:\Users\HomePC\Downloads\ISO-6490-1-1985.pdf`. The four-page PDF identifies itself as ISO 6490/1-1985 (E), first edition 1985-11-01, and includes the cover, foreword, and both technical pages. SHA-256: `5086F882D54F5909FF69F8BFA9E19460C17F822BFE802997E90FB9DB098BC5FE`; size 615,500 bytes. The copy carries an iTeh preview watermark. The public ISO catalogue and preview corroborate the publication identity and first technical page, but the supplied full copy's provenance and redistribution permission have not been independently established.

The complete text of the supplied copy was reviewed for clauses 1-10. The facts and locators below describe this copy and should be confirmed against an authorised controlled publication before treating the software as a verified ISO implementation. This review paraphrases procedure content rather than reproducing the standard.

## Clause mapping and implementation boundary

| Clause | Source content checked | Software treatment |
|---|---|---|
| 1, printed p. 1 | Animal feeding stuffs; stated calcium scope greater than 1 g/kg | Scope is recorded as context; function does not decide method suitability or reject numeric results outside that scope. |
| 3, printed p. 1 | Ash, acid dissolution, calcium oxalate precipitation, sulfuric-acid dissolution, permanganate titration | Method summary only; no wet-chemistry procedure is implemented. |
| 4, printed p. 1 | Reagent identities, concentrations and permanganate equivalent-concentration convention | Reagent details are transcribed in the companion research record; the calculator explicitly requests `c(1/5 KMnO4)`. |
| 5, printed p. 1 | Furnace, dish, P16 sintered-glass crucible, bath, beakers, volumetric flask and balance | Recorded as method requirements; software does not control equipment. |
| 7.2-7.3, printed p. 1-2 | Test portion, ashing, dissolution, 250 mL test solution, 10-40 mg calcium aliquot, precipitation and titration preparation | Summarised in the companion research record. Not implemented or enforced by the API. |
| 7.4, printed p. 2 | Two test portions from the same test sample | Duplicate helper accepts two numeric results only; sample identity and performance conditions are caller responsibilities. |
| 8.1, printed p. 2 | Calcium equation and arithmetic-mean/reporting rule | Directly transcribed from the supplied full copy; formula status awaits source provenance confirmation. |
| 8.2, printed p. 2 | Absolute and relative repeatability thresholds | Implemented as numeric difference limits selected from the unrounded mean. |
| 9.2-9.3, printed p. 2 | Mineral-only acid dissolution, carbonate-fusion option for acid-difficult phosphate products, second precipitation where magnesium may exceed calcium or is uncertain | Documented as method notes only; software does not select or implement these routes. |
| 10, printed p. 2 | Test report content | Software returns numeric data/status only; it does not generate a compliant laboratory report. |

The reagent record in the companion document includes the listed acid concentrations/densities and solution concentrations. Do not use this summary as a substitute for the complete standard's preparation instructions or laboratory safety controls.

## Clause 8.1 equation and independent derivation

The supplied copy states, in g/kg:

`X = (20.04 × V × c / m) × (250 / V')`

where `V` is titre in mL, `c` is exact `c(1/5 KMnO4)` in mol/L, `m` is sample mass in g, and `V'` is aliquot volume in mL. The fixed 250 mL is the complete test-solution volume described in clause 7.3.2.

Independent stoichiometric check: in acidic solution, two permanganate molecules oxidise five oxalate ions. One mole of calcium oxalate provides one mole of oxalate. The permanganate equivalent concentration convention therefore lets the titre yield calcium equivalents directly. Calcium has molar mass about 40.078 g/mol and valence two, so its equivalent mass is 20.039 g/equivalent, rounded in the source equation to 20.04. Titre `V` mL at `c` equivalents/L corresponds to `V*c/1000` equivalents; multiplying by 20.04 gives grams Ca in the aliquot. Scaling by `250/V'` gives grams in the full test solution. Expressing that amount per `m` grams sample in g/kg contributes `1000/m`; this cancels the mL-to-L factor 1/1000 and yields the source equation.

Dimensional form: `(g/equivalent) × (equivalent/L) × (mL × L/1000 mL) × (250 mL/V' mL) × (1000 g-sample/kg / m g-sample)` reduces to g/kg. The aliquot ratio is dimensionless.

`c(1/5 KMnO4)` is not molecular molarity. Under this convention 0.100 mol/L corresponds to 0.0200 mol/L molecular KMnO4. Supplying the molecular molarity to a function expecting the standard convention makes the result five times too low. The API parameter and docstring state the convention directly.

Independent arithmetic cases (not laboratory observations):

| V | c(1/5 KMnO4) | m | V' | Result |
|---:|---:|---:|---:|---:|
| 10.00 mL | 0.1000 mol/L | 5.00 g | 25.0 mL | 40.08 g/kg |
| 20.00 mL | 0.1000 mol/L | 2.50 g | 50.0 mL | 80.16 g/kg |
| 7.99 mL | 0.1000 mol/L | 1.00 g | 10.0 mL | 400.299 g/kg |

Expected values were computed independently from the written equation and are hard-coded in `tests/laboratory/test_iso_6490.py`; tests do not derive expected outputs from the function.

## Repeatability implementation

The supplied copy requires two determinations. For mean calcium below 50 g/kg, the absolute difference limit is 1 g/kg. At 50 g/kg or more, the difference limit is 2% of the mean. A rounded arithmetic mean is reportable only after passing the applicable comparison; the helper returns `None` for its reportable value after failure while retaining both determinations, mean, observed difference and limit. Exact half-unit values are rounded half-up in software as an explicit convention for “nearest 1 g/kg.” The method's requirement that duplicate runs be simultaneous or in rapid succession by the same analyst is not machine-verifiable here.

## Matrix notes

Clause 9.2 permits HCl dissolution without ashing when a test sample consists exclusively of mineral substances. It separately describes carbonate fusion for acid-difficult products including aluminocalcium phosphates. This does not establish that every limestone, feed-grade calcium carbonate, mineral mixture or premix is a suitable matrix. Pure mineral material may meet the stated condition, but dissolution, impurity profile, recovery and method fitness still need laboratory assessment. Premixes with organic carriers do not automatically qualify as exclusively mineral. Clause 9.3 calls for a second oxalate precipitation if magnesium may exceed calcium or where there is doubt; the software does not implement it.

An elemental-calcium result is distinct from carbonate reported as CaCO3 equivalent. Neither result alone certifies the chemical purity of limestone.

## Evidence and limitations

- Direct reading of the formula and procedural requirements: examined in the supplied complete watermarked copy; source verification remains **pending** because copy provenance is unauthenticated.
- Independent algebra/stoichiometry and hand examples: documented above; this checks the equation's consistency, not the source's authenticity.
- Software tests: synthetic computational checks only.
- Laboratory/experimental/interlaboratory validation and expert review: not performed.
- No claim of ISO certification, conformity, regulatory endorsement, laboratory accreditation, recovery, or method fitness for any specific matrix.

Companion research summary: `research/literature_reviews/ISO_6490-1_elemental_calcium_research.md`.

The authoritative equation/function registries and generated applicability
matrix were left unchanged. Their current tests require a fixed equation count
and complete verification evidence for every registered equation. This
watermarked source copy does not justify adding verified registry evidence;
the standalone API and source review therefore remain outside those registries
until provenance can be authenticated and the registry checks can be extended
without weakening existing evidence requirements.
