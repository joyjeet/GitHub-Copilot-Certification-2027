"""Test setup for the Chapter 5 exercise.

Adds the sample application (src/python) to sys.path and loads the implementation under test from the
folder given with --impl (default: this folder, the reference implementation).
"""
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
def weekend_surcharge(request):
    chosen = request.config.getoption("--impl")
    folder = Path(chosen) if chosen else Path(__file__).resolve().parent
    if not folder.is_absolute():
        folder = Path.cwd() / folder
    source = folder / "weekend_pricing.py"
    if not source.is_file():
        pytest.fail(f"{source} does not exist")
    spec = importlib.util.spec_from_file_location("weekend_pricing_under_test", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "weekend_surcharge"):
        pytest.fail(f"{source} has no function named weekend_surcharge yet")
    return module.weekend_surcharge
