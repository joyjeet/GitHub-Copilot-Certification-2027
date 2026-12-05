"""Test setup for this chapter's exercise.

By default the tests load YOUR file from this folder. Set the environment variable TRAILHEAD_TARGET=solution to run
the same tests against the reference solution in solutions/<chapter>/.
"""
import importlib.util
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "src" / "python"))   # makes `import trailhead` work


@pytest.fixture(scope="session")
def load_exercise():
    def _load(name: str):
        use_solution = os.environ.get("TRAILHEAD_TARGET", "").lower() == "solution"
        folder = REPO / "solutions" / HERE.name if use_solution else HERE
        spec = importlib.util.spec_from_file_location(f"{HERE.name}_{name}", folder / f"{name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    return _load
