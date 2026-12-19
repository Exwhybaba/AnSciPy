# Calcium methods for limestone and feed-grade calcium carbonate

**Research date:** 2026-12-19
**Purpose:** Select defensible, separately named calculation methods for total elemental calcium and carbonate content expressed as calcium carbonate.
**Status:** Research/design report only. No method-specific code is authorized or implemented by this report.

## Executive recommendation

“Calcium content” and “calcium carbonate content” are different measurands.
AnSciPy should not turn one into the other by assuming that all calcium is in
CaCO3 or that all detected carbonate is calcium carbonate.

For **carbonate content conventionally expressed as CaCO3 in feed**, the most
implementable source reviewed is Commission Implementing Regulation (EU)
2025/782, Annex, Part P, read with Regulation (EC) No 152/2009. It explicitly
sets a feed method: release CO2 from carbonates with hydrochloric acid,
compare its volume with pure CaCO3 under the same conditions, and report
carbonate content as CaCO3. It excludes feed containing iron carbonate. Its
specified equation is straightforward and the method uses a calcimeter rather
than AAS or ICP. This is **not a measurement of elemental calcium** and is
not proof of CaCO3 phase purity in materials containing other carbonates.

For **total elemental calcium in feed-grade mineral ingredients**, AOAC
Official Method 935.13 is the leading method candidate for AnSciPy's animal
feed audience. The method is titled “Calcium in Animal Feed: Wet Ash Method”
and its published extract explicitly provides different aliquot/titrant
guidance for mineral feeds. The method is listed in the 22nd edition of
AOAC's Official Methods of Analysis (2023). It relies on calcium oxalate and
permanganate titration and refers to AOAC 927.02 for the titration sequence.
The complete licensed method, exact calculation, current method status,
interferences, and precision information must be reviewed before
implementation. The wet-ashing option uses perchloric acid, a serious
laboratory hazard; the method also describes a dry-ash preparation.

ISO 6490-1:1985 is a current, feed-specific alternative for elemental
calcium. ISO's public catalogue describes calcium oxalate precipitation and
potassium permanganate titration, and gives applicability for products above
1 g/kg. That concentration threshold includes limestone, but the public
preview does not establish method performance specifically on feed-grade
limestone or calcium carbonate. Its full text should be compared with AOAC
935.13 before the method choice is frozen.

For **high-calcium limestone as a mineral/industrial material**, ASTM C25-24
is the strongest matrix-specific analytical-method candidate located. Its
scope names high-calcium and dolomitic limestone and describes preferred
classical referee methods plus optional methods. Its contents list an
alternative EDTA titration for calcium and magnesium oxides (Section 31) and
a calcium-carbonate-equivalent method (Section 33). ASTM C706-19, reapproved
in 2025, is the relevant ASTM product specification for limestone supplied
for animal-feed use. The public ASTM summaries do not expose enough of C706
or C25 to determine which exact C25 procedure C706 requires or to assess its
equation, interferences, precision, or matrix-specific suitability. These
full standards must be obtained and compared before coding or claiming
compliance.

Recommended implementation order after approval and source review:

1. Add a clearly named carbonate-equivalent calculation based on EU
   2025/782 Part P, with output explicitly labelled “carbonate content as
   CaCO3 equivalent.”
2. Add one method-specific elemental-calcium calculation only after comparing
   the licensed complete texts of AOAC 935.13 and ISO 6490-1. Use ASTM C25/C706
   as the limestone-specific contract/specification path if the target user
   needs ASTM acceptance or referee testing.
3. Keep the existing `calcium_from_digest` as a general post-measurement
   mass-balance helper. Do not replace it or present it as either assay.

The present choice between AOAC and ISO for total Ca is provisional because
the full methods and numerical performance data were not available in
authoritative public previews. No method is endorsed for a particular
laboratory until its controlled procedure, calibration, reference materials,
and matrix validation are established.

## Measurands and relationships

| Requested result | What it means | Suitable method family | What it does not establish |
|---|---|---|---|
| Total elemental Ca, mass fraction | All calcium measured after a validated decomposition/separation | Calcium-specific titration, AAS, ICP-OES/ICP-AES, or a suitable limestone reference method | CaCO3 content or mineral phase |
| Carbonates expressed as CaCO3 equivalent | Carbonate-derived CO2 response normalized against pure CaCO3 | EU 2025/782 feed calcimeter method | Elemental Ca or selective CaCO3 purity where other carbonates are present |
| Calcium carbonate equivalent / neutralizing value | Acid-neutralizing capacity expressed relative to CaCO3 | ASTM C25 Section 33 or liming-material method | Total elemental Ca; complete carbonate speciation |

For pure stoichiometric CaCO3, calcium is about 40.04% by mass. This
stoichiometric factor is not a valid purity correction for an impure limestone,
a dolomitic material, or an ingredient containing other calcium compounds.
AnSciPy must not convert a carbonate-equivalent result to elemental Ca unless
the chemical composition assumptions are separately supported.

## Candidate method comparison

“Not located in the reviewed public source” means that no numerical value or
claim is made here; it does not mean the full controlled standard lacks it.
Cost and throughput comments are qualitative technical inferences from the
listed apparatus and procedure, not published cost studies or performance
measurements.

| Candidate | Status and intended matrix | Principle / result | Matrix fit | Accuracy and precision evidence located | Practicality, cost and throughput | Interferences and limitations | AnSciPy assessment |
|---|---|---|---|---|---|---|---|
| Commission Implementing Regulation (EU) 2025/782; Regulation 152/2009 Annex III, Part P | Current EU legal method added in 2025 for carbonate determination in feed; excludes feed with iron carbonate | Acid release of CO2; compare sample gas volume with gas from 0.5 g pure CaCO3; report % w/w carbonate as CaCO3 equivalent. Equation: `X = V × 100 / (V1 × 2m)` where V and V1 are CO2 volumes in mL and m is sample mass in g. | Explicitly feed-facing and potentially useful for carbonate-rich feed materials. It is not an elemental-Ca assay. Does not isolate CaCO3 from other carbonates. | The act specifies a comparator method but does not provide interlaboratory precision or trueness figures in the reviewed text. No numeric performance claims made. | Low instrument capital relative to AAS/ICP: calcimeter, reference CaCO3 and wet chemistry. Manual gas evolution and equilibration imply modest throughput. These cost/throughput comments are inference. | Excludes iron carbonate; gas leaks, temperature/pressure changes, incomplete reaction, gas solubility, and endpoint stability are practical risks inferred from gas-volume measurement. Must match reference/sample conditions and apparatus. | **Recommend first for carbonate-equivalent calculation** because scope, comparator, and formula are public and directly feed-oriented. Label as CaCO3-equivalent carbonate, not elemental calcium or guaranteed CaCO3 purity. |
| AOAC Official Method 935.13, *Calcium in Animal Feed: Wet Ash Method* | Included in AOAC Official Methods of Analysis, 22nd ed. (2023); listing says First Action 1935, Final Action 1951. Feed method includes mineral-feed-specific aliquot/titrant guidance. | Wet-ash or dry-ash sample preparation; calcium oxalate precipitation and permanganate titration via referenced AOAC 927.02 procedure; result is elemental Ca. Exact final calculation must be read from the controlled method. | Strongest directly feed/mineral-feed match identified for total Ca. Public extract explicitly calls out mineral feeds, but it does not prove validation on every limestone/CaCO3 matrix. | AOAC extract gives a titrant-volume target (at least about 20 mL in the cited edition extract) as a precision consideration, but no repeatability/reproducibility figures were located. Current status and complete validation data require the full method. | Conventional volumetric equipment and furnace are less capital-intensive than ICP/AAS, but the method is manual and likely lower-throughput. Wet route uses nitric and perchloric acids; perchloric acid requires dedicated, suitable facilities and procedures. | Sample preparation, precipitation conditions, co-precipitation, endpoint, titrant standardization and blank treatment must be checked in 935.13 and referenced 927.02. Highly hazardous wet-ash route is a material safety limitation. | **Lead candidate for elemental Ca in feed/mineral feed**, subject to complete primary-source review and matrix validation. Do not implement from web extracts. |
| ISO 6490-1:1985, *Animal feeding stuffs — Determination of calcium content — Part 1: Titrimetric method* | ISO catalogue lists Published/current; last confirmed 2021. Applies to products with contents above 1 g/kg. | Ash, dissolve ash in HCl, precipitate calcium as calcium oxalate, dissolve precipitate in sulfuric acid and titrate oxalate with standard KMnO4. Result: calcium content. | Feed-specific, and the stated concentration threshold includes limestone. Public abstract does not specifically name feed-grade limestone or prove validation there. | Public preview has no precision/trueness values. Full text needed. | Furnace, filtration and volumetric titration; moderate manual effort, no spectrometer required. Throughput/cost are qualitative inference. | The public abstract does not expose interferences, detailed procedure controls or precision. These must be reviewed in the full method. | **Strong alternative/cross-check for elemental Ca.** Compare full text and accessibility with AOAC 935.13 before choosing a single AnSciPy method. |
| ASTM C25-24, *Standard Test Methods for Chemical Analysis of Limestone, Quicklime, and Hydrated Lime* | ASTM lists C25-24 active. Scope is high-calcium and dolomitic limestone, quicklime and hydrated lime; standard/preferred and optional methods. | Contents list calcium and magnesium oxides, alternative EDTA titration (Section 31), and calcium carbonate equivalent (Section 33), among other procedures. The exact formulas and which sections are best for total Ca require full text. | Excellent stated limestone-material fit; not specifically an animal-feed method. The full method must show it is appropriate to the feed-grade product specification. | Official summary says methods provide accurate and reliable analysis and preferred methods are used for referee analyses; no numerical precision/bias results were present in the reviewed public summary. | Classical reference procedures and optional instrumental methods; operational cost and throughput depend on the selected section and lab equipment. | Standard itself cautions that sample preparation affects precision/bias for lime products; it says other calcareous materials may need known-interference compensation. | **Best limestone-specific ASTM analytical candidate**, especially where a contract/specification invokes ASTM. Review full Section 31/33 and C706 relationship before selection. |
| ASTM C706-19, reapproved 2025, *Standard Specification for Limestone for Animal Feed Use* | ASTM identifies active C706-19 and current reapproval. Product specification for limestone as animal-feed mineral supplement. | Specification, not by itself a calcium assay. Public abstract says chemical requirements and sieve analysis; exact chemical acceptance requirements and test-method references require full text. | Strong product-use match for feed limestone. It is not automatically applicable to precipitated feed-grade calcium carbonate or every jurisdiction/customer contract. | No assay precision values in public abstract. A product specification's limits are not method validation evidence. | Does not itself implement an assay; cost/throughput depend on referenced methods. | Full text needed to establish chemical criteria, sampling, and adopted test method. | **Use as a feed-limestone specification context**, not as the equation source unless its controlled text explicitly defines the applicable assay. |
| ISO 6869:2000, *Animal feeding stuffs — Determination … — Method using atomic absorption spectrometry* | ISO lists Published/current; last confirmed 2022. Feed AAS method. | AAS elemental determination; full sample preparation/calculation details were not available in the public catalogue abstract. | Feed-oriented but no explicit mineral limestone applicability established in reviewed public source. | Public source reviewed contained no numerical performance information. | Needs AAS, lamp/gas supply, trained operator; potentially higher routine throughput after setup than manual titration. These are general instrument-practice inferences. | Matrix/chemical interference handling and sample preparation require full text. | **Instrumental comparator candidate**, not the first low-cost AnSciPy method without source and matrix evidence. |
| ISO 27085:2009, ICP-AES | ISO catalogue now lists this edition withdrawn. Its scope note says other more precise techniques are available for products above 5% mineral content. | ICP-AES elemental result with digestion/calibration and mass-balance calculation. | It includes high-mineral products but explicitly cautions on precision; not preferred for high-mineral limestone from current evidence. | Historical precision details are in the full standard; not reviewed here. | High instrument cost, high sample throughput where ICP is available (general inference). | The source's >5% note is the key limitation; matrix and calibration concerns remain. | Retain only as historical calculation corroboration, not as selected method. |
| AOAC 968.31 | AOAC/Codex references describe a complexometric titration method for processed fruits and vegetables. | Calcium in processed produce. | Wrong matrix for feed and limestone. | Not considered. | Not considered. | Matrix scope does not match. | **Exclude** from feed/limestone method selection. |

## Method evaluation by criterion

### Matrix suitability

- For total calcium in feed mineral ingredients, AOAC 935.13 is the most
  directly scoped candidate found because the AOAC method entry distinguishes
  mineral feeds from grain feeds in aliquot and titrant guidance.
- ISO 6490-1 is a current feed method and its stated `>1 g/kg` applicability
  includes the expected concentration class of limestone, but limestone
  validation must be established from the full standard or laboratory data.
- ASTM C25-24 directly covers high-calcium and dolomitic limestone. ASTM
  C706-19 is directly for limestone supplied as animal feed. The controlled
  texts are needed to understand whether and how C25 methods satisfy C706.
- EU Part P has a direct feed scope for carbonates expressed as CaCO3, except
  iron-carbonate feeds. It does not selectively quantify elemental calcium.

### Accuracy and precision

No method-specific numerical recovery, bias, repeatability, reproducibility,
or uncertainty data are quoted in this report because they were not available
in the authoritative public previews inspected. AOAC's titrant-volume
instruction is an operational precision target, not a precision estimate.
ASTM C25's referee-method language is not a numerical performance claim.
The selected implementation will require independent calculations, CRM or
proficiency-sample comparisons where available, and eventually laboratory
validation. Code tests alone do not establish analytical trueness.

### Practicality, cost, and throughput

Classical titrations require less capital than ICP/AAS but are manual and
depend on analyst technique, reagent standardization, precipitation and
endpoint control. AOAC's perchloric-acid wet digestion is an important safety
and facility constraint; it should not be presented as a casual feed-mill
bench procedure. Calcimeter carbonate testing requires relatively simple
apparatus and reference material, but gas-volume measurements are sensitive
to leaks and environmental conditions. Instrument methods may process many
samples once calibrated, but demand capital, maintenance and trained staff.
These are general technical assessments, not measured cost or throughput
comparisons; local quotations, safety rules and workload should govern a
laboratory's selection.

### Interferences and scope boundaries

- A calcium assay reports elemental Ca only if the method's dissolution and
  separation recover calcium from the target material and control relevant
  co-elements.
- EU Part P responds to acid-released carbonate as CaCO3 equivalent and
  expressly excludes iron carbonate. Mg carbonate and other carbonates can
  contribute a signal, so the number is not necessarily actual CaCO3 purity.
- Limestone may be high-calcium or dolomitic. Total calcium and CaCO3
  equivalent differ when magnesium carbonate, noncarbonate matter, moisture,
  or other calcium phases are present.
- AOAC 935.13/927.02 and ISO 6490-1 must be reviewed for sample mass,
  aliquot, reagent concentration, blank, matrix tolerance, and reporting
  basis before AnSciPy encodes their calculations.
- ISO 27085's withdrawn status and >5% mineral-content caution make it a
  poor default for high-calcium limestone, notwithstanding its valid historic
  concentration-volume mass balance.

## Proposed AnSciPy design

Keep the existing generic function unchanged:

- `anscipy.laboratory.calcium_from_digest` remains a post-measurement
  concentration-volume-sample-mass conversion for elemental Ca measurements.
  It does not perform AOAC, ISO, ASTM, AAS or ICP procedures.

Add distinct, method-named functions only after approval and exact-source
review:

1. `carbonate_equivalent_from_calcimeter(...)` in
   `anscipy.laboratory.carbonates`, returning **% w/w carbonate expressed as
   CaCO3 equivalent** from sample CO2 volume, reference CO2 volume, and sample
   mass. The function should name the EU method/version, enforce positive
   masses and reference gas volume, validate blank/test-control treatment if
   the controlled method requires it, and not label the result elemental Ca
   or actual CaCO3 purity.
2. A method-specific calcium titration function in
   `anscipy.laboratory.calcium_titration` after AOAC 935.13 versus ISO 6490-1
   is decided from full texts. Candidate inputs include sample and blank
   titration values, titrant concentration, original test mass, solution
   volume and aliquot volume, plus moisture/reporting basis. The exact
   signature must follow the selected standard's calculation, not this
   preliminary list. It should report elemental Ca in explicit units and
   retain traceability to method edition and source locator.

Each method record should separately track source identification, status,
method applicability, equation extraction, implementation, independent
numerical verification, expert review, and laboratory validation. Do not
claim “ISO compliant,” “AOAC compliant,” or ASTM conformity based only on
matching one equation.

## Proposed verification plan

After full standards are obtained under legitimate access:

1. Compare the controlled method's scope, named matrix, preparation route,
   calculation, reporting basis, interferences, and precision clauses with
   this report. Record exact clause/table/page locations in a source review.
2. Independently derive the unit conversion and, for titration, the
   stoichiometric factor from the stated reaction and standardized titrant.
   Keep the method's blank and aliquot conventions explicit.
3. For EU Part P, independently verify the formula with a reference gas
   volume and at least two sample masses. Do not obtain expected values by
   calling the AnSciPy function.
4. Include synthetic cases for reference/control comparison, blank handling,
   dilution/aliquot, high-calcium samples, reporting basis and unit conversion.
   Label these software verification only.
5. Compare candidate methods on certified calcium-carbonate/limestone
   reference materials or interlaboratory data. Document certificate
   traceability, matrix, uncertainty and permitted use. Without such material,
   do not claim independent analytical validation.
6. Have a feed/analytical chemist review the method record and a laboratory
   validate its own complete procedure before routine use.

## Repository inspection before implementation

The existing project already has:

- `anscipy.laboratory.calcium_from_digest`, the general unit-aware elemental
  digest mass-balance helper;
- `anscipy.qc.assess_specification`, a generic explicit-rule limit assessment;
- Pint-backed units in `anscipy.core.units` and `UnitError`,
  `ScientificDomainError`, and scalar validators in `anscipy.core`;
- laboratory and QC tests under `tests/laboratory` and `tests/qc`;
- YAML equation/function/reference/validation registries, evidence review
  records, and the generated applicability matrix;
- the laboratory/QC roadmap at `docs/laboratory_qc_roadmap.md`.

No method-specific oxalate/permanganate titration or calcimeter-carbonate
function was found in the inspected source. The generic digest helper should
not be duplicated; the EU carbonate equation and an oxalate titration are
distinct analytical calculations and need separate traceable registrations.

The working tree was already dirty during this research: it contains the
calcium/QC pilot and its documentation, registry and tests. This report does
not commit, stage, or rewrite that work.

## Sources reviewed

Primary or official sources:

- [Commission Implementing Regulation (EU) 2025/782](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32025R0782), adding the carbonate method as Part P to Regulation (EC) No 152/2009. Its recitals explain the method's reintroduction for carbonate quantification in feed and required calcium-carbonate declarations.
- [Consolidated Regulation (EC) No 152/2009](https://eur-lex.europa.eu/eli/reg/2009/152/2025-05-14/eng), current consolidated feed-analysis framework including Part P.
- [ISO 6490-1:1985 catalogue](https://www.iso.org/standard/12861.html), current status, stated scope and principle.
- [ISO 6869:2000 catalogue](https://www.iso.org/standard/33707.html), current status and AAS method identity.
- [ISO 27085:2009 catalogue](https://www.iso.org/standard/51114.html), withdrawn status and ICP-AES scope.
- [ASTM C25-24 catalogue](https://store.astm.org/standards/c25), current limestone scope, referee/optional method distinction, and section index.
- [ASTM C706-19 catalogue](https://store.astm.org/c0706-19.html), animal-feed limestone specification scope. ASTM lists the reapproved 2025 edition as active.
- [AOAC Official Methods of Analysis, 22nd edition, Method 935.13](https://doi.org/10.1093/9780197610145.003.1431), publisher chapter record and extract; full method access is restricted.
- [Codex method listing for AOAC 968.31](https://www.fao.org/fao-who-codexalimentarius/sh-proxy/en/?lnk=1&url=https%253A%252F%252Fworkspace.fao.org%252Fsites%252Fcodex%252FMeetings%252FCX-713-23%252Fal30_27e.pdf#page=55), identifying that method as processed-fruit-and-vegetable calcium analysis, not feed analysis.

Secondary or non-authoritative copies were not used to establish method
equations, numeric performance, or standard status. The maintainer's prior
ISO 27085 text/PDF was used only for the already documented historical
arithmetic cross-check; it does not establish an authoritative controlled
copy.
