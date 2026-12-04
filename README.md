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


    ### Nutrient basis conversions

    AnSciPy supports nutrient concentration and feed mass
    conversions between as-fed and dry matter reporting bases.

    ```python
    from anscipy.feeds import (
        as_fed_mass,
        as_fed_to_dry_matter,
        convert_nutrient_basis,
        dry_matter_mass,
        dry_matter_to_as_fed,
    )

    # Convert as-fed crude protein to dry matter basis.
    as_fed_to_dry_matter(20, 80)
    # 25.0

    # Convert dry matter crude protein to as-fed basis.
    dry_matter_to_as_fed(25, 80)
    # 20.0

    # Standardise a nutrient to another moisture basis.
    convert_nutrient_basis(20, 80, 90)
    # 22.5

    # Calculate dry matter in 100 kg of fresh feed.
    dry_matter_mass(100, 70)
    # 70.0

    # Calculate fresh feed required for 70 kg of dry matter.
    as_fed_mass(70, 70)
    # 100.0
    ```

    Concentration and mass units are preserved. These calculations
    assume that the measured constituent is conserved and that
    only water content changes.


### Detergent fibre analysis

AnSciPy provides functions for calculating detergent
fibre fractions and estimating non-fibre carbohydrates.

```python
from anscipy.feeds import (
    neutral_detergent_fibre,
    acid_detergent_fibre,
    acid_detergent_lignin,
    hemicellulose,
    cellulose,
    non_fibre_carbohydrate,
)

# Calculate fibre fractions from laboratory measurements.
ndf = neutral_detergent_fibre(1.0, 0.60)
adf = acid_detergent_fibre(1.0, 0.35)
adl = acid_detergent_lignin(1.0, 0.08, 0.02)

# Estimate fibre components by difference.
hemi = hemicellulose(ndf, adf)
cell = cellulose(adf, adl)

# Estimate protein-corrected non-fibre carbohydrate.
nfc = non_fibre_carbohydrate(
    dry_matter_percent=100,
    crude_protein_percent=12,
    ether_extract_percent=3,
    ash_percent=8,
    ndf_percent=ndf,
    ndicp_percent=2,
)

print(f"NDF: {ndf:.2f}%")
print(f"ADF: {adf:.2f}%")
print(f"ADL: {adl:.2f}%")
print(f"Hemicellulose: {hemi:.2f}%")
print(f"Cellulose: {cell:.2f}%")
print(f"NFC: {nfc:.2f}%")
```

Expected output:

```text
NDF: 60.00%
ADF: 35.00%
ADL: 6.00%
Hemicellulose: 25.00%
Cellulose: 29.00%
NFC: 19.00%
```

All composition measurements must use a consistent
reporting basis.

Fibre component estimates require compatible analytical
methods and appropriate residue corrections.

NFC is estimated by difference and is not a direct
measurement of carbohydrate composition or digestibility.

The examples use synthetic measurements for demonstration.



## License

AnSciPy is distributed under the BSD 3-Clause License.

See the [LICENSE](LICENSE) file for details.

## Citation

If you use AnSciPy in academic or scientific research,
please refer to the [CITATION.cff](CITATION.cff) file.
