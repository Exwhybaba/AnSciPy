from pathlib import Path
import sys

# Add the source directory so Sphinx can import AnSciPy.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

project = "AnSciPy"
author = "Oyelayo Seye Daniel"
release = "0.1.0a1"
version = release

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx_autodoc_typehints",
]

# Generate autosummary pages when requested.
autosummary_generate = True

# Improve presentation of Python type annotations.
autodoc_typehints = "description"
autodoc_typehints_format = "short"

# Support Markdown documentation.
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}
root_doc = "index"
myst_heading_anchors = 3

# HTML documentation theme.
html_theme = "furo"
html_title = "AnSciPy Documentation"

# Exclude generated and temporary files.
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]
