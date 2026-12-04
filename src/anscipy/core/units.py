"""Scientific measurement units for AnSciPy.

This module provides a shared unit registry for scientific
calculations across the AnSciPy ecosystem.
"""

from pint import UnitRegistry

# Shared scientific unit registry.
ureg = UnitRegistry()

# Convenient alias for creating physical quantities.
Q_ = ureg.Quantity

__all__ = ["ureg", "Q_"]
