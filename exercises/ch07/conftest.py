"""Test setup for the Chapter 7 exercise.

By default the tests check YOUR file, exercises/ch07/tests.instructions.md. Set the environment variable
TRAILHEAD_TARGET=solution to check the reference file in solutions/ch07/ instead.
"""
import os
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


@pytest.fixture(scope="session")
def repo() -> Path:
    return REPO


@pytest.fixture(scope="session")
def learner_file() -> Path:
    use_solution = os.environ.get("TRAILHEAD_TARGET", "").lower() == "solution"
    folder = REPO / "solutions" / HERE.name if use_solution else HERE
    return folder / "tests.instructions.md"
