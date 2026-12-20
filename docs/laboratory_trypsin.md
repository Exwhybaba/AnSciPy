# Trypsin inhibition calculations for soya products

The `anscipy.laboratory` module provides post-measurement calculations from
ISO 14902:2001. It does not perform extraction, enzyme incubation,
colorimetry, centrifugation, or method selection.

`trypsin_inhibition_percent` calculates the blank-corrected inhibition
percentage in clause 10.1 from four absorbance readings. The method measures
residual trypsin activity with an L-BAPA substrate at 410 nm.

```python
from anscipy.laboratory import trypsin_inhibition_percent

inhibition = trypsin_inhibition_percent(
    standard_absorbance=0.40,
    standard_blank_absorbance=0.02,
    sample_absorbance=0.21,
    sample_blank_absorbance=0.02,
)
```

This example calculates 50% inhibition. The method calls for preparing three
extract dilutions so at least one result is expected to fall between 40% and
60%. Values outside 0–100 are returned without clipping and should be
reviewed as assay results.

`check_trypsin_working_solution` applies the clause 9.4 check to the
blank-corrected response for a trypsin working solution. It reports whether
the difference is within 0.380 ± 0.050 absorbance units. Passing this control
does not establish that the full assay or a sample result is valid.

`trypsin_inhibitor_activity_mg_per_g` calculates TIA from the inhibition
percentage, trypsin mass, selected Annex A extract volume, and sample mass.
It applies the method's dilution factor and conversion constant, then rounds
to 0.1 mg/g. The caller supplies the extract volume selected from the method's
dilution scheme; the function does not select it from an expected TIA or apply
the 0.5 mg/g detection limit.

```python
from anscipy.laboratory import trypsin_inhibitor_activity_mg_per_g

tia = trypsin_inhibitor_activity_mg_per_g(
    inhibition_percent=50,
    trypsin_mass_mg=27,
    sample_extract_volume_ml=76,
    sample_mass_g=1,
)
```

This example returns 0.5 mg/g. It is a calculation example, not an assay
measurement or analytical validation. ISO 14902 specifies this method for
soya products; applicability to other matrices is not established.

See the [source review](https://github.com/Exwhybaba/AnSciPy/blob/main/research/validation/equation_reviews/ISO-14902_trypsin.md)
for source locators, assumptions, and evidence limits. The supplied PDF copy's
provenance has not been authenticated and no laboratory validation is claimed.
