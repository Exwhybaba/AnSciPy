"""Tests for the AnSciPy package."""


def test_package_import():
    """Verify that AnSciPy can be imported."""
    import anscipy

    assert anscipy is not None


def test_package_version():
    """Verify that the package exposes a version."""
    import anscipy

    assert isinstance(anscipy.__version__, str)
    assert anscipy.__version__


def test_core_modules():
    """Verify that the foundational modules are importable."""
    from anscipy import core, feeds, nutrition, production

    assert core is not None
    assert feeds is not None
    assert nutrition is not None
    assert production is not None
