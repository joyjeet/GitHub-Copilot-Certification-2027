"""Test setup for the Chapter 8 exercise: adds src/python to sys.path and loads bundle.py and receipt.py from --impl."""
import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src" / "python"))


def pytest_addoption(parser):
    try:
        parser.addoption("--impl", default=None, help="folder that contains the implementation to check")
    except ValueError:      # another chapter's conftest registered the same option in this run
        pass


def _load(request, filename, attribute):
    chosen = request.config.getoption("--impl")
    folder = Path(chosen) if chosen else Path(__file__).resolve().parent
    if not folder.is_absolute():
        folder = Path.cwd() / folder
    source = folder / filename
    if not source.is_file():
        pytest.fail(f"{source} does not exist")
    spec = importlib.util.spec_from_file_location(f"ch08_{source.stem}_under_test", source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module          # dataclasses look the module up while the class is created
    spec.loader.exec_module(module)
    if not hasattr(module, attribute):
        pytest.fail(f"{source} has no function named {attribute} yet")
    return getattr(module, attribute)


@pytest.fixture(scope="session")
def bundle_quote(request):
    return _load(request, "bundle.py", "bundle_quote")


@pytest.fixture(scope="session")
def format_receipt(request):
    return _load(request, "receipt.py", "format_receipt")
