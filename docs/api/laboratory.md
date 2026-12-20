# Laboratory

The laboratory package exports calculations that operate on supplied
measurements. They do not perform laboratory procedures. Implementation does
not by itself establish independent scientific, experimental, or laboratory
validation. Refer to the individual docstrings and the
[laboratory/QC roadmap](../laboratory_qc_roadmap.md) for stated scope and
limitations.

## Calcium

```{autofunction} anscipy.laboratory.calcium_from_digest
```

```{autofunction} anscipy.laboratory.iso_6490_calcium_g_per_kg
```

```{autoclass} anscipy.laboratory.CalciumDuplicateResult
   :members:
```

```{autofunction} anscipy.laboratory.evaluate_iso_6490_duplicates
```

## Phosphorus

```{autofunction} anscipy.laboratory.total_phosphorus_percent_from_digest
```

```{autoclass} anscipy.laboratory.PhosphorusDuplicateResult
   :members:
```

```{autofunction} anscipy.laboratory.evaluate_total_phosphorus_duplicates
```

## Carbonates

```{autofunction} anscipy.laboratory.carbonate_equivalent_from_calcimeter
```

## Trypsin

```{autofunction} anscipy.laboratory.trypsin_inhibition_percent
```

```{autofunction} anscipy.laboratory.trypsin_inhibitor_activity_mg_per_g
```

```{autoclass} anscipy.laboratory.TrypsinActivityCheck
   :members:
```

```{autofunction} anscipy.laboratory.check_trypsin_working_solution
```
