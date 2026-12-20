# AnSciPy

**An open-source scientific computing library for Animal Science.**

AnSciPy provides reusable computational tools for animal nutrition,
feed science, laboratory calculations, quality control and related
scientific disciplines.

The project aims to make scientific calculations more accessible,
transparent, reproducible and easier to integrate into Python-based
research and practical workflows.

## Project status

AnSciPy is currently in **pre-alpha development**.

The first public pre-release, `0.1.0a1`, is available on PyPI.
The package and its scientific capabilities are still under active
development.

Not every implemented calculation has undergone independent scientific,
experimental or laboratory validation.

## Installation

Install AnSciPy from PyPI:

```bash
pip install anscipy
```

## Documentation

Explore the existing documentation:

```{toctree}
:maxdepth: 2
:caption: Scientific and Laboratory Documentation

api/index
laboratory_qc_roadmap
laboratory_phosphorus
laboratory_trypsin
scientific/applicability_and_evidence
scientific/equation_applicability_matrix
```

## Scientific evidence and limitations

AnSciPy distinguishes between:

- **Implemented:** a calculation or software utility exists in the package.
- **Source verified:** the calculation has been checked against its identified documentary source.
- **Independently validated:** the calculation or method has supporting independent numerical, experimental, laboratory or expert evidence.

These categories are not interchangeable. Passing software tests does not, by itself, establish scientific or laboratory validity.

## Project links

- [PyPI package](https://pypi.org/project/anscipy/)
- [GitHub repository](https://github.com/Exwhybaba/AnSciPy)
