"""Core scientific computing infrastructure for AnSciPy."""

from anscipy.core.conversions import (
    convert_units,
    percentage_to_ppm,
    percentage_to_proportion,
    ppm_to_percentage,
    ppm_to_proportion,
    proportion_to_percentage,
    proportion_to_ppm,
)
from anscipy.core.exceptions import (
    AnSciPyError,
    ModelApplicabilityError,
    ScientificDomainError,
    UnitError,
    ValidationError,
)
from anscipy.core.units import Q_, ureg
from anscipy.core.validation import (
    validate_non_negative,
    validate_numeric,
    validate_percentage,
    validate_positive,
    validate_proportion,
    validate_range,
)

__all__ = [
    "Q_",
    "ureg",
    "AnSciPyError",
    "ValidationError",
    "UnitError",
    "ScientificDomainError",
    "ModelApplicabilityError",
    "validate_numeric",
    "validate_positive",
    "validate_non_negative",
    "validate_range",
    "validate_percentage",
    "validate_proportion",
    "convert_units",
    "percentage_to_proportion",
    "proportion_to_percentage",
    "proportion_to_ppm",
    "ppm_to_proportion",
    "percentage_to_ppm",
    "ppm_to_percentage",
]
