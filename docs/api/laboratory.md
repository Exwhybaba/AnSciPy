# Laboratory

The laboratory package exports calculations that operate on supplied
measurements. They do not perform laboratory procedures. Implementation does
not by itself establish independent scientific, experimental, or laboratory
validation. Refer to the individual docstrings and the
[laboratory/QC roadmap](../laboratory_qc_roadmap.md) for stated scope and
limitations.

## Calcium

```{eval-rst}
.. autofunction:: anscipy.laboratory.calcium_from_digest
```

```{eval-rst}
.. autofunction:: anscipy.laboratory.iso_6490_calcium_g_per_kg
```

```{eval-rst}
.. autoclass:: anscipy.laboratory.CalciumDuplicateResult
   :members:
```

```{eval-rst}
.. autofunction:: anscipy.laboratory.evaluate_iso_6490_duplicates
```

## Phosphorus

```{eval-rst}
.. autofunction:: anscipy.laboratory.total_phosphorus_percent_from_digest
```

```{eval-rst}
.. autoclass:: anscipy.laboratory.PhosphorusDuplicateResult
   :members:
```

```{eval-rst}
.. autofunction:: anscipy.laboratory.evaluate_total_phosphorus_duplicates
```

## Carbonates

```{eval-rst}
.. autofunction:: anscipy.laboratory.carbonate_equivalent_from_calcimeter
```

## Trypsin

```{eval-rst}
.. autofunction:: anscipy.laboratory.trypsin_inhibition_percent
```

```{eval-rst}
.. autofunction:: anscipy.laboratory.trypsin_inhibitor_activity_mg_per_g
```

```{eval-rst}
.. autoclass:: anscipy.laboratory.TrypsinActivityCheck
   :members:
```

```{eval-rst}
.. autofunction:: anscipy.laboratory.check_trypsin_working_solution
```
