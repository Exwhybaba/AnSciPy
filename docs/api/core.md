# Core

The core package exports shared units, conversions, input validation, and
exception types.

## Units

`ureg` is the shared Pint `UnitRegistry` created by AnSciPy. `Q_` is an alias
for `ureg.Quantity`, used to create quantities associated with that registry.

```{eval-rst}
.. autodata:: anscipy.core.Q_
```

## Unit conversions

```{eval-rst}
.. autofunction:: anscipy.core.convert_units
```

```{eval-rst}
.. autofunction:: anscipy.core.percentage_to_proportion
```

```{eval-rst}
.. autofunction:: anscipy.core.proportion_to_percentage
```

```{eval-rst}
.. autofunction:: anscipy.core.proportion_to_ppm
```

```{eval-rst}
.. autofunction:: anscipy.core.ppm_to_proportion
```

```{eval-rst}
.. autofunction:: anscipy.core.percentage_to_ppm
```

```{eval-rst}
.. autofunction:: anscipy.core.ppm_to_percentage
```

## Input validation

```{eval-rst}
.. autofunction:: anscipy.core.validate_numeric
```

```{eval-rst}
.. autofunction:: anscipy.core.validate_positive
```

```{eval-rst}
.. autofunction:: anscipy.core.validate_non_negative
```

```{eval-rst}
.. autofunction:: anscipy.core.validate_range
```

```{eval-rst}
.. autofunction:: anscipy.core.validate_percentage
```

```{eval-rst}
.. autofunction:: anscipy.core.validate_proportion
```

## Exceptions

```{eval-rst}
.. autoclass:: anscipy.core.AnSciPyError
```

```{eval-rst}
.. autoclass:: anscipy.core.ValidationError
```

```{eval-rst}
.. autoclass:: anscipy.core.UnitError
```

```{eval-rst}
.. autoclass:: anscipy.core.ScientificDomainError
```

```{eval-rst}
.. autoclass:: anscipy.core.ModelApplicabilityError
```
