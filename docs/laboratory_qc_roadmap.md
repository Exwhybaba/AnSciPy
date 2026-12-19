# Laboratory calculations and QC roadmap

## Audit checkpoint

The equation applicability and evidence matrix is complete for the 26
currently registered equations. Original-source examination is documented
for all 26. This is source verification; independent numerical,
laboratory, experimental and expert validation remain separate and pending.
The existing feed APIs and registry are retained.

## Smallest useful pilot

The pilot now provides three small, composable capabilities:

1. `anscipy.laboratory.calcium_from_digest` converts a **measured elemental
   calcium concentration in a sample digest** into a mass fraction in the
   original sample, accounting for digest volume, further dilution, blank,
   sample mass and as-fed/dry-matter reporting basis.
2. `anscipy.qc.assess_specification` assesses a caller-supplied value against
   caller-supplied limits under either point comparison or an explicit
   uncertainty guard-band rule.
3. `anscipy.laboratory.carbonate_equivalent_from_calcimeter` calculates feed
   carbonate content as CaCO3 equivalent from sample and pure-CaCO3 control
   gas volumes using EU Regulation 2025/782 Part P.

The calculation does not digest a sample, calibrate an instrument, select a
method, infer calcium carbonate, set specifications, or establish lab
fitness. Its mass-balance arithmetic has been cross-checked against clause
10.4 of ISO 27085:2009. ISO marks that edition withdrawn; its scope says other
more precise techniques are available for products above 5% mineral content.
This makes the standard a historical arithmetic cross-check, not a method
recommendation for limestone. The function does not perform ISO's
method-specific water-content correction. Use a current method validated for
the target matrix and purpose. This source cross-check is not laboratory
validation.

## Method selection before implementation

The research review separates total elemental calcium from carbonate content
reported as calcium carbonate equivalent. The latter is implemented from
Commission Implementing Regulation (EU) 2025/782, Annex Part P. For elemental
calcium in mineral feed, AOAC 935.13 is the lead
candidate and ISO 6490-1:1985 is a current alternative; full primary methods
must be examined before choosing or encoding one. ASTM C25-24 and C706-19
(reapproved 2025) are additional limestone-specific references. See the
[calcium method research report](../research/literature_reviews/calcium_methods_for_limestone_and_feed_calcium_carbonate.md)
for the comparison, source limitations and proposed APIs.

The EU calcimeter method reports feed carbonates as CaCO3 equivalent. It does
not report elemental calcium or guarantee actual CaCO3 purity when other
carbonates are present. `anscipy.laboratory.carbonate_equivalent_from_calcimeter`
implements its section 6 arithmetic. It does not perform the assay. Part P
excludes feed where iron carbonate is present. An elemental-calcium titration
remains unimplemented until the controlled full text of a selected method is
available for review; the public ISO catalogue abstract does not expose its
calculation details.

## Staged implementation

| Stage | Scope | Gate before advancing |
|---|---|---|
| 1. Pilot calculation | Calcium digest mass balance and QC limit assessment | Independently cross-check equations and unit cases; source and method boundaries documented |
| 2. General lab utilities | Dilution, blank correction, calibration results, repeatability and recovery | Define input/output quantities, source basis and tests for each utility |
| 3. Method-specific calcium | EU carbonate-equivalent calculation is implemented; keep it separate from elemental calcium assay | Obtain a controlled full text of AOAC 935.13, ISO 6490-1 or another selected method; inspect exact equation, scope, interferences and precision before implementation |
| 4. QC statistics | Replicate agreement, control charts and uncertainty-aware decisions | Define control material, sampling frequency, statistical assumptions and decision rules |
| 5. Lab validation | Compare implementation with independent calculations and real lab records | Permissioned, traceable reference cases and laboratory review; no synthetic cases promoted as lab evidence |

Do not add a LIMS, sample tracking, supplier management or production
workflow. Keep method selection and acceptance limits with the laboratory.

## Initial calcium example

For a digest whose measured calcium concentration is 20 mg/L, final digest
volume is 250 mL, and original sample mass is 2.5 g:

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

# Limits below are placeholders. Replace them with the applicable
# customer, regulatory, or validated internal specification and rule.
assessment = assess_specification(
    calcium_mg_kg,
    "mg/kg",
    basis="as_fed",
    minimum=1500,
    maximum=2500,
    decision_rule="simple_acceptance",
)
```

The result is 2000 mg/kg elemental calcium; this is a synthetic arithmetic
example, not a calcium assay result or a recommended limestone specification.
The caller must document the analytical method, calibration, blank, aliquot
and dilution chain, reporting basis, specification source and decision rule.

## Scientific references

- ISO 6490-1:1985, *Animal feeding stuffs — Determination of calcium content
  — Part 1: Titrimetric method*. The method scope applies to feed calcium
  above 1 g/kg; its principle uses calcium oxalate precipitation and
  potassium permanganate titration. [ISO catalogue](https://committee.iso.org/standard/12861.html?browse=tc).
- ISO 6869:2000, *Animal feeding stuffs — Determination of the contents of
  calcium, copper, iron, magnesium, manganese, potassium, sodium and zinc —
  Method using atomic absorption spectrometry*. ISO lists this edition as
  current after 2022 confirmation; feed applicability is public, but mineral-
  limestone method suitability and performance still require full-source
  review. [ISO catalogue](https://www.iso.org/standard/33707.html).
- ISO 27085:2009, *Animal feeding stuffs — Determination of calcium, sodium,
  phosphorus, magnesium, potassium, iron, zinc, copper, manganese, cobalt,
  molybdenum, arsenic, lead and cadmium by ICP-AES*. Clause 10.4 was used to
  cross-check the digest mass-balance expression. ISO now lists this edition
  as withdrawn; the scope warns that other more precise techniques are
  available for products above 5% mineral content. It is not recommended here
  as a current limestone method. [ISO catalogue](https://www.iso.org/standard/51114.html).
- Commission Implementing Regulation (EU) 2025/782, Annex Part P,
  *Determination of carbonates*. The method reports carbonate content
  conventionally as CaCO3 equivalent in feed, except where iron carbonate is
  present. It does not determine elemental calcium. [Official regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32025R0782).

These references establish recognized feed-calcium methods, not validation
of AnSciPy's calculation or a laboratory's implementation. The ISO titration
method requires its full controlled text for method-specific calculation;
the public preview inspected for this roadmap exposed only part of the
method. This documentation does not reproduce a proprietary standard.

## Validation status

The new functions are software utilities with unit/boundary tests and worked
mass-balance examples. No independent laboratory dataset, proficiency test,
or expert review is claimed. Specification compliance is meaningful only
when a valid supplied specification and applicable decision rule are used.

Research targets for magnesium, trypsin inhibitor activity, and mycotoxin
calculations are tracked in the
[laboratory expansion audit](../research/literature_reviews/laboratory_minerals_antinutritional_mycotoxins_audit.md).
Those methods remain unimplemented until their source and method-specific
calculation details have been reviewed.
