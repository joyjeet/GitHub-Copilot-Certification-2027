"""Test setup for the Chapter 9 exercise: finds run-tests.sh in --impl (default: the reference in scripts/)."""
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]


def pytest_addoption(parser):
    try:
        parser.addoption("--impl", default=None, help="folder that contains the implementation to check")
    except ValueError:      # another chapter's conftest registered the same option in this run
        pass


@pytest.fixture(scope="session")
def script(request):
    chosen = request.config.getoption("--impl")
    folder = Path(chosen) if chosen else REPO / "scripts"
    if not folder.is_absolute():
        folder = Path.cwd() / folder
    source = folder / "run-tests.sh"
    if not source.is_file():
        pytest.fail(f"{source} does not exist")
    return source
