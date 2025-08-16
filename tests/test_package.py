"""Test suite for mytypy."""

def test_version():
    """Verify package exposes version."""
    import mytypy
    assert mytypy.__version__
