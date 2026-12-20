# Core

The core package exports shared units, conversions, input validation, and
exception types.

## Units

`ureg` is the shared Pint `UnitRegistry` created by AnSciPy. `Q_` is an alias
for `ureg.Quantity`, used to create quantities associated with that registry.

```{autodata} anscipy.core.Q_
```

## Unit conversions

```{autofunction} anscipy.core.convert_units
```

```{autofunction} anscipy.core.percentage_to_proportion
```

```{autofunction} anscipy.core.proportion_to_percentage
```

```{autofunction} anscipy.core.proportion_to_ppm
```

```{autofunction} anscipy.core.ppm_to_proportion
```

```{autofunction} anscipy.core.percentage_to_ppm
```

```{autofunction} anscipy.core.ppm_to_percentage
```

## Input validation

```{autofunction} anscipy.core.validate_numeric
```

```{autofunction} anscipy.core.validate_positive
```

```{autofunction} anscipy.core.validate_non_negative
```

```{autofunction} anscipy.core.validate_range
```

```{autofunction} anscipy.core.validate_percentage
```

```{autofunction} anscipy.core.validate_proportion
```

## Exceptions

```{autoclass} anscipy.core.AnSciPyError
```

```{autoclass} anscipy.core.ValidationError
```

```{autoclass} anscipy.core.UnitError
```

```{autoclass} anscipy.core.ScientificDomainError
```

```{autoclass} anscipy.core.ModelApplicabilityError
```
