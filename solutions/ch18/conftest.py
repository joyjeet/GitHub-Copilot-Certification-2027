"""Test setup for the capstone (Chapter 18).

Adds the sample application (src/python) to sys.path and loads the implementation under test from the folder
given with --impl (default: this folder, the reference solution). The implementation file must be named
late_returns.py and must import the pricing rules with `from trailhead.pricing import ...`.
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
def late_returns(request):
    chosen = request.config.getoption("--impl")
    folder = Path(chosen) if chosen else Path(__file__).resolve().parent
    if not folder.is_absolute():
        folder = Path.cwd() / folder
    source = folder / "late_returns.py"
    if not source.is_file():
        pytest.fail(f"{source} does not exist")
    spec = importlib.util.spec_from_file_location("late_returns_under_test", source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module     # dataclasses look the module up while the class is created
    spec.loader.exec_module(module)
    if not hasattr(module, "settle_late_return"):
        pytest.fail(f"{source} has no function named settle_late_return yet")
    return module
