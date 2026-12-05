"""Safety net and finish line for the Chapter 13 exercise.

Part 1 (behaviour) passes on the starter and must keep passing after every step you take.
Part 2 (modernization) fails on the starter. You are done when everything passes.
"""
import ast
import inspect
from pathlib import Path

import pytest

import my_report
from my_report import make_report
from trailhead.legacy_report import make_report as legacy_make_report

RENTALS = [
    {"customer": "Avery", "item": "tent", "days": 2, "total": "36.00"},
    {"customer": "Blake", "item": "kayak", "days": 1, "total": "42.50"},
    {"customer": "Avery", "item": "stove", "days": 3, "total": "oops"},
]
TREE = ast.parse(Path(my_report.__file__).read_text())


# ---- Part 1: behaviour that must not change -----------------------------------------------------

@pytest.mark.parametrize("fmt", ["txt", "csv"])
def test_same_text_as_legacy(fmt):
    assert make_report(RENTALS, fmt=fmt, totals={}) == legacy_make_report(RENTALS, fmt=fmt, totals={})


def test_missing_total_counts_as_zero():
    rows = [{"customer": "Casey", "item": "backpack", "days": 12}]
    assert make_report(rows, fmt="csv", totals={}) == "customer,item,days,total\nCasey,backpack,12,0.00\n"


def test_unknown_format_returns_none():
    assert make_report(RENTALS, fmt="xml", totals={}) is None


def test_writes_file_and_creates_the_folder(tmp_path):
    out = tmp_path / "reports" / "r.txt"
    text = make_report(RENTALS, out=str(out), totals={})
    assert out.read_text() == text


def test_caller_can_pass_a_totals_dictionary():
    running = {}
    make_report(RENTALS, totals=running)
    make_report(RENTALS, totals=running)
    assert running == {"Avery": 72.0, "Blake": 85.0}


# ---- Part 2: the modernization (fails on the starter) ---------------------------------------------

def test_totals_are_not_shared_between_calls():
    first = make_report(RENTALS)
    second = make_report(RENTALS)
    assert first == second
    assert "Avery        total $   36.00" in second


def test_no_mutable_default_arguments():
    for value in make_report.__defaults__ or ():
        assert not isinstance(value, (dict, list, set))


def test_no_bare_except():
    bare = [node.lineno for node in ast.walk(TREE) if isinstance(node, ast.ExceptHandler) and node.type is None]
    assert bare == [], f"bare except on line(s) {bare}"


def test_pathlib_instead_of_os_path():
    imported = {alias.name for node in ast.walk(TREE) if isinstance(node, ast.Import) for alias in node.names}
    imported |= {node.module for node in ast.walk(TREE) if isinstance(node, ast.ImportFrom)}
    assert "os" not in imported and "os.path" not in imported
    assert "pathlib" in imported


def test_no_percent_formatting():
    percent = [node.lineno for node in ast.walk(TREE)
               if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod)
               and isinstance(node.left, ast.Constant) and isinstance(node.left.value, str)]
    assert percent == [], f"%-formatting on line(s) {percent}"


def _body_lines(function: ast.FunctionDef) -> int:
    """Lines from the first statement after the docstring to the end of the function."""
    body = function.body
    if ast.get_docstring(function) is not None and len(body) > 1:
        body = body[1:]
    return function.end_lineno - body[0].lineno + 1


def test_no_function_body_is_longer_than_20_lines():
    long = {node.name: _body_lines(node) for node in ast.walk(TREE)
            if isinstance(node, ast.FunctionDef) and _body_lines(node) > 20}
    assert long == {}, f"split these functions: {long}"


def test_make_report_has_a_docstring():
    assert inspect.getdoc(make_report)
