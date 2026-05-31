"""Test basic package structure."""

def test_package_imports():
    """Verify package can be imported."""
    import synthia
    assert synthia.__version__ is not None
