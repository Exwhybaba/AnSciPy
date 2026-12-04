# AnSciPy

**Animal Science Python**

*Open-source scientific computing for Animal Science.*

## Overview

AnSciPy is an open-source Python library designed to provide scientifically grounded computational tools for Animal Science, agricultural research and livestock production.

The project aims to bridge the gap between established animal science knowledge and modern scientific computing by translating scientific equations, mathematical models, analytical methods and research techniques into accessible, reusable Python functions.

## Vision

To become a comprehensive, reliable and accessible scientific computing ecosystem for Animal Science worldwide.

## Mission

To empower animal scientists, researchers, students, educators and industry professionals with transparent, reproducible and scientifically validated computational tools.

## Scientific Scope

AnSciPy aims to support:

- Animal nutrition and feed science
- Agricultural biochemistry and metabolism
- Animal genetics and breeding
- Animal physiology and reproduction
- Animal growth and development
- Animal production and management
- Animal health and welfare
- Animal products and processing
- Pasture and forage science
- Environmental sustainability
- Biostatistics and experimental research
- Precision animal science

## Scientific Principles

The project is guided by the following principles:

- Scientific accuracy
- Transparent methodologies
- Traceable scientific references
- Reproducibility
- Species-specific applicability
- Standardised measurement units
- Open-source collaboration
- Continuous scientific validation

## Development Status

AnSciPy is currently in the pre-alpha development stage.

The scientific knowledge framework and initial software architecture are under development. The library is not yet intended for production use or professional scientific decision-making.

## Founder

Oyelayo Seye Daniel

Animal Science | Agricultural Biochemistry and Nutrition | Scientific Computing

## Contributing

Contribution guidelines will be introduced as the project develops.


## Quick Start

AnSciPy currently provides foundational scientific computing
utilities and initial feed proximate analysis functions.

### Feed Chemistry

```python
from anscipy.feeds import (
    dry_matter,
    moisture_content,
    dry_matter_from_dish,
)

# Calculate dry matter percentage
dm = dry_matter(100, 88)
print(dm)  # 88.0

# Calculate apparent moisture percentage
moisture = moisture_content(dm)
print(moisture)  # 12.0

# Calculate dry matter from laboratory measurements
dm_lab = dry_matter_from_dish(
    dish_mass=30,
    dish_original_mass=35,
    dish_dry_mass=34.4,
)

print(round(dm_lab, 2))  # 88.0
```

### Scientific Unit Conversion

```python
from anscipy.core import convert_units

energy = convert_units(
    3200,
    "kilocalorie/kg",
    "megajoule/kg",
)

print(energy)  # 13.3888
```

## Scientific Validation

AnSciPy maintains a structured scientific knowledge registry
connecting computational functions to scientific equations,
references, assumptions, limitations and benchmark cases.

The project currently uses:

- Automated unit tests
- Analytical benchmark tests
- Boundary condition tests
- Mathematical consistency tests
- Documentation tests
- Statement and branch coverage analysis

Passing computational benchmarks does not replace independent
experimental validation or scientific peer review.


## License

AnSciPy is distributed under the BSD 3-Clause License.

See the [LICENSE](LICENSE) file for details.

## Citation

If you use AnSciPy in academic or scientific research,
please refer to the [CITATION.cff](CITATION.cff) file.
