# Laboratory calculations and QC roadmap

## Audit checkpoint

The scientific registries currently contain 30 equations: 29 are marked
`source_verified` and one is pending source verification. They also contain 31
function specifications, 31 validation records, and 131 synthetic benchmark
cases. These counts do not include the proposed ISO 6490-1 repeatability
equation or function. Registry status is not evidence of independent numerical,
experimental, laboratory, or expert validation. Synthetic benchmarks check
software behavior for their specified cases and do not establish scientific
or laboratory validity. The [registries](https://github.com/Exwhybaba/AnSciPy/blob/main/registry/README.md) and
[applicability and evidence matrix](scientific/equation_applicability_matrix.md)
are authoritative for current records and evidence status.

The ISO 6490-1 scalar calculator is implemented, but its source verification
is pending because the examined source copy has unauthenticated provenance.
`evaluate_iso_6490_duplicates` is an implemented numeric helper; its
repeatability rule remains pending registry review and source verification.
The proposed repeatability equation and function have not been added to the
registries.

## Implemented laboratory and QC APIs

The following public signatures were checked against the current
implementation:

- `calcium_from_digest(measured_concentration, concentration_unit, digest_volume, volume_unit, sample_mass, mass_unit, *, dilution_factor=1, blank_concentration=0, reporting_basis="as_fed", dry_matter_percent=None, output_unit="mg/kg") -> float` converts a measured digest concentration to sample elemental-calcium mass fraction. It accounts for units, digest volume, dilution, blank, and as-fed or dry-matter basis. It has an arithmetic cross-check against ISO 27085:2009 clause 10.4; that edition is withdrawn and is not a current method recommendation.
- `iso_6490_calcium_g_per_kg(titre_volume_ml, permanganate_equivalent_concentration_mol_per_l, sample_mass_g, aliquot_volume_ml) -> float` calculates elemental calcium in g/kg from supplied ISO 6490-1 titration quantities. The concentration input is the exact equivalent concentration `c(1/5 KMnO4)`, not molecular KMnO4 molarity. Source verification is pending because the examined copy's provenance is unauthenticated.
- `evaluate_iso_6490_duplicates(first_result_g_per_kg, second_result_g_per_kg) -> CalciumDuplicateResult` evaluates the numeric duplicate criterion and returns a structured result. Its repeatability rule remains pending registry review and source verification. It cannot establish that the determinations met the method's procedural conditions.
- `carbonate_equivalent_from_calcimeter(sample_co2_ml, reference_co2_ml, sample_mass_g) -> float` calculates feed carbonate content as CaCO3 equivalent under EU Regulation 2025/782 Part P. It is not an elemental-calcium result. Part P excludes feed containing iron carbonate.
- `total_phosphorus_percent_from_digest(calibrated_concentration_ug_per_ml, sample_mass_g, *, digest_volume_ml=500, dilution_factor=1) -> float` calculates total elemental phosphorus as percent from a calibration-derived digest concentration. It does not perform digestion or the assay.
- `evaluate_total_phosphorus_duplicates(first_result_percent, second_result_percent) -> PhosphorusDuplicateResult` evaluates numeric duplicate results under the documented method rule; passing the numeric comparison does not validate the assay.
- `trypsin_inhibition_percent(standard_absorbance, standard_blank_absorbance, sample_absorbance, sample_blank_absorbance) -> float`, `trypsin_inhibitor_activity_mg_per_g(inhibition_percent, trypsin_mass_mg, sample_extract_volume_ml, sample_mass_g) -> float`, and `check_trypsin_working_solution(working_solution_absorbance, blank_absorbance) -> TrypsinActivityCheck` provide post-measurement calculations and an absorbance response check for the documented ISO 14902 soya-product assay context.
- `assess_specification(value, unit, *, basis, minimum=None, maximum=None, uncertainty=None, decision_rule="simple_acceptance") -> SpecificationAssessment` assesses caller-supplied values and limits under a caller-selected rule. It does not set suitable limits or establish regulatory compliance. It is not in the current function registry; a future design proposal should define how non-equation utility specifications are represented.

These APIs calculate from supplied data. They do not prepare samples, calibrate
instruments, conduct assays, select methods, or establish laboratory fitness.

## Method selection and limitations

The elemental-calcium calculator and carbonate-equivalent calculator answer
different questions. ISO 6490-1 calculates elemental calcium from titration
inputs. EU Regulation 2025/782 Part P reports feed carbonates conventionally
as CaCO3 equivalent; it does not determine elemental calcium or establish
actual CaCO3 purity when other carbonates are present. Part P excludes feed
where iron carbonate is present. The calculator implements the stated
calculation only, not the assay or its sample preparation.

The calcium digest mass-balance expression has an arithmetic cross-check
against ISO 27085:2009 clause 10.4. ISO lists that edition as withdrawn; it is
not recommended here as a current method, particularly for limestone. The
function does not perform ISO's method-specific water correction. Select a
current method validated for the target matrix and purpose. See the
[calcium methods research report](https://github.com/Exwhybaba/AnSciPy/blob/main/research/literature_reviews/calcium_methods_for_limestone_and_feed_calcium_carbonate.md)
for method comparisons and source limitations.

The ISO 6490-1 scalar implementation has pending source verification because
the examined source copy has unauthenticated provenance. Its calculation and
repeatability handling do not establish that a laboratory followed the full
method or that the method is fit for a particular matrix. The repeatability
helper's association with a registry equation remains proposed and pending
review.

The EU phosphorus calculator uses the routine photometric method's 500 mL
digest pathway described in Annex III, Part N of Regulation (EU) 2024/771.
It does not perform the assay or infer available phosphorus. Method-specific
scope and assumptions are in the
[phosphorus documentation](laboratory_phosphorus.md). The trypsin APIs are
post-measurement utilities for the documented soya-product assay; they do not
establish assay or matrix validation. See the
[trypsin documentation](laboratory_trypsin.md).

## Staged implementation and evidence

| Stage | Scope | Gate before advancing |
|---|---|---|
| 1. Existing calculations | Digest calcium, ISO titrimetric calcium, carbonate equivalent, phosphorus, and trypsin APIs | Keep method scope and evidence status visible for each API |
| 2. Registry design | Review the proposed ISO duplicate repeatability equation/function association; separately design registry support for non-equation utilities if needed | Approve exact records and verify the validator supports their return types and evidence fields |
| 3. General laboratory utilities | Consider dilution, calibration, recovery, and other utilities | Define quantities, source basis, output types, and evidence needs before implementation |
| 4. QC statistics | Replicate agreement, control charts, and uncertainty-aware decisions | Define control materials, sampling, statistical assumptions, and decision rules |
| 5. Laboratory validation | Compare implementations with independent calculations and traceable laboratory records | Use permissioned, traceable cases and qualified review; never treat synthetic cases as laboratory evidence |

Do not add a LIMS, sample tracking, supplier management, or production
workflow. Keep method selection and acceptance limits with the laboratory.

## Initial calcium example

For a digest whose measured elemental-calcium concentration is 20 mg/L, final
digest volume is 250 mL, and original sample mass is 2.5 g:

```python
from anscipy.laboratory import calcium_from_digest
from anscipy.qc import assess_specification

calcium_mg_kg = calcium_from_digest(
    measured_concentration=20,
    concentration_unit="mg/L",
    digest_volume=250,
    volume_unit="mL",
    sample_mass=2.5,
    mass_unit="g",
    reporting_basis="as_fed",
)

# Illustrative limits only. Supply the applicable specification and rule.
assessment = assess_specification(
    calcium_mg_kg,
    "mg/kg",
    basis="as_fed",
    minimum=1500,
    maximum=2500,
    decision_rule="simple_acceptance",
)
```

The result is 2000 mg/kg elemental calcium. This synthetic arithmetic example
is not an assay result or a recommended specification. The caller must
document the method, calibration, blank, aliquot and dilution chain, reporting
basis, specification source, and decision rule.

## Scientific references

- ISO 6490-1:1985, *Animal feeding stuffs — Determination of calcium content —
  Part 1: Titrimetric method*. The method scope applies to feed calcium above
  1 g/kg; its principle uses calcium oxalate precipitation and potassium
  permanganate titration. [ISO catalogue](https://committee.iso.org/standard/12861.html?browse=tc).
- ISO 6869:2000, *Animal feeding stuffs — Determination of the contents of
  calcium, copper, iron, magnesium, manganese, potassium, sodium and zinc —
  Method using atomic absorption spectrometry*. [ISO catalogue](https://www.iso.org/standard/33707.html).
- ISO 27085:2009, *Animal feeding stuffs — Determination of calcium, sodium,
  phosphorus, magnesium, potassium, iron, zinc, copper, manganese, cobalt,
  molybdenum, arsenic, lead and cadmium by ICP-AES*. Clause 10.4 was used as
  an arithmetic cross-check. ISO lists this edition as withdrawn.
  [ISO catalogue](https://www.iso.org/standard/51114.html).
- Commission Implementing Regulation (EU) 2025/782, Annex Part P,
  *Determination of carbonates*. It reports carbonate content conventionally
  as CaCO3 equivalent and excludes feed containing iron carbonate.
  [Official regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32025R0782).
- Commission Implementing Regulation (EU) 2024/771, Annex III, Part N,
  *Determination of phosphorus*. The implementation covers its routine
  photometric digest calculation pathway.
  [Official regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R0771).
- ISO 14902:2001, *Animal feeding stuffs — Determination of trypsin inhibitor
  activity of soya products*. The documented utilities cover specified
  post-measurement calculations, not the full assay.
  [ISO catalogue](https://www.iso.org/standard/23717.html).

These sources and reviews establish provenance or calculation context only;
they do not by themselves validate AnSciPy's implementation or a laboratory's
results.

## Validation status

Source verification, independent numerical validation, experimental
validation, laboratory validation, and expert review are distinct evidence
categories. Registry status records these separately. The ISO 6490-1 source
copy examined for the calculator has unauthenticated provenance, so source
verification remains pending. Synthetic benchmarks and software tests check
implementation behavior for defined cases; they do not establish independent
scientific, experimental, or laboratory validity. No laboratory dataset,
proficiency-test result, or expert validation is claimed here.

Research targets for magnesium and mycotoxin calculations remain under review.
Trypsin calculations are implemented for the documented API scope, but this
does not establish independent or laboratory validation. See the
[laboratory expansion audit](https://github.com/Exwhybaba/AnSciPy/blob/main/research/literature_reviews/laboratory_minerals_antinutritional_mycotoxins_audit.md).
