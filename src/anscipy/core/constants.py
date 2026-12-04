"""Shared physical constants and exact conversion factors.

Physical constants are based on the International System
of Units (SI).

References
----------
Bureau International des Poids et Mesures (BIPM).
The International System of Units (SI), 9th edition.

https://www.bipm.org/en/publications/si-brochure
"""

from anscipy.core.units import Q_

# Exact SI defining constants.
AVOGADRO_CONSTANT = Q_(6.02214076e23, "1/mol")

BOLTZMANN_CONSTANT = Q_(1.380649e-23, "joule/kelvin")

# Derived molar gas constant.
GAS_CONSTANT = AVOGADRO_CONSTANT * BOLTZMANN_CONSTANT

# Conventional standard acceleration due to gravity.
STANDARD_GRAVITY = Q_(9.80665, "meter/second**2")

# Exact measurement conversion factors.
GRAMS_PER_KILOGRAM = 1000

MILLIGRAMS_PER_GRAM = 1000

MICROGRAMS_PER_MILLIGRAM = 1000

JOULES_PER_THERMOCHEMICAL_CALORIE = 4.184

PERCENTAGE_FACTOR = 100

PARTS_PER_MILLION_FACTOR = 1_000_000

SECONDS_PER_MINUTE = 60

MINUTES_PER_HOUR = 60

HOURS_PER_DAY = 24

SECONDS_PER_DAY = 86400
