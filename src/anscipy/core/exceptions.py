"""Custom exceptions for AnSciPy."""


class AnSciPyError(Exception):
    """Base exception for AnSciPy-specific errors."""


class ValidationError(AnSciPyError, ValueError):
    """Raised when a scientific input fails validation."""


class UnitError(AnSciPyError, ValueError):
    """Raised when a scientific unit is invalid or incompatible."""


class ScientificDomainError(ValidationError):
    """Raised when an input falls outside a scientific domain."""


class ModelApplicabilityError(AnSciPyError, ValueError):
    """Raised when a scientific model is applied outside its valid scope."""
