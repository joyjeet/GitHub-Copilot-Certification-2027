"""Test setup for the Chapter 10 exercise: adds src/python to sys.path and loads loyalty.py from --impl."""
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


@pytest.fixture(scope="session")
def loyalty(request):
    chosen = request.config.getoption("--impl")
    folder = Path(chosen) if chosen else Path(__file__).resolve().parent
    if not folder.is_absolute():
        folder = Path.cwd() / folder
    source = folder / "loyalty.py"
    if not source.is_file():
        pytest.fail(f"{source} does not exist")
    spec = importlib.util.spec_from_file_location("ch10_loyalty_under_test", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name in ("loyalty_points", "award_points"):
        if not hasattr(module, name):
            pytest.fail(f"{source} has no function named {name}")
    return module
