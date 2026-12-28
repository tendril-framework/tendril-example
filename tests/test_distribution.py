"""Check the installed distribution, even before its first module exists."""

from importlib.metadata import distribution


def test_installed_distribution() -> None:
    dist = distribution("tendril-example")
    assert dist.version
    files = {str(path) for path in dist.files or ()}
    assert "tendril/__init__.py" not in files
    assert not any(path.endswith("/.gitkeep") for path in files)
