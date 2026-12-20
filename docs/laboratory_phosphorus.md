# Total phosphorus calculation utility

`anscipy.laboratory.total_phosphorus_percent_from_digest` calculates total
elemental phosphorus from a concentration read from a laboratory calibration
curve. It does not digest the sample, fit the calibration curve, perform
blank correction, or choose a method.

The implementation follows the ordinary 500 mL digest arithmetic described
in Annex III, Part N of Commission Regulation (EC) No 152/2009 as amended by
Commission Implementing Regulation (EU) 2024/771. The source method is
photometric molybdovanadate at 430 nm. It is particularly intended for lower
phosphorus feed; gravimetry may be appropriate for high-phosphorus products.
Special preparation for mucilage-rich materials is not represented.

```python
from anscipy.laboratory import total_phosphorus_percent_from_digest

phosphorus_percent = total_phosphorus_percent_from_digest(
    calibrated_concentration_ug_per_ml=20,
    sample_mass_g=1,
    digest_volume_ml=500,
    dilution_factor=10,
)
```

This synthetic example returns 10.0% elemental P. The equation is a
dimensional mass-balance derivation:

```text
P (%) = concentration (µg/mL) × dilution factor × digest volume (mL)
        / [10,000 × sample mass (g)]
```

No P-to-P2O5 conversion is made. The result is on the weighed sample basis.
The chosen method must support that sample matrix and result range; local
method validation and reporting requirements still apply. Do not interpret
total P as available, digestible, inorganic, or phytate P.

`evaluate_total_phosphorus_duplicates` implements the EU method's numeric
repeatability limits: 3% relative to the higher result below 5% P, or 0.15
percentage points at or above 5%. It uses the pair mean to select the limit
when the two results straddle 5%; confirm that convention with the laboratory
procedure. Passing this check does not certify method compliance.

See the [source review](https://github.com/Exwhybaba/AnSciPy/blob/main/research/literature_reviews/phosphorus_determination_research.md)
and [equation review](https://github.com/Exwhybaba/AnSciPy/blob/main/research/validation/equation_reviews/EU-2024-771_total_phosphorus.md)
for method scope, matrix limits, evidence distinctions, and provenance.
