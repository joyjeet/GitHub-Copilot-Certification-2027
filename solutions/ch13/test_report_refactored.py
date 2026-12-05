"""The refactored report must print the same text as the legacy function for the pinned cases,
and must NOT share totals between calls."""
import pytest

import report_refactored
from report_refactored import make_report
from trailhead.legacy_report import make_report as legacy_make_report

# The same rows as src/python/tests/test_legacy_report.py (the characterization tests).
RENTALS = [
    {"customer": "Avery", "item": "tent", "days": 2, "total": "36.00"},
    {"customer": "Blake", "item": "kayak", "days": 1, "total": "42.50"},
    {"customer": "Avery", "item": "stove", "days": 3, "total": "oops"},
]
MORE_CASES = {
    "pinned rows": RENTALS,
    "no rows": [],
    "missing total": [{"customer": "Casey", "item": "backpack", "days": 12}],
    "total is None": [{"customer": "Casey", "item": "backpack", "days": 4, "total": None}],
    "numbers and long names": [
        {"customer": "Montgomery-Smythe", "item": "kayak-double", "days": 30, "total": 1275},
        {"customer": "Al", "item": "stove", "days": 1, "total": 6.25},
    ],
}


@pytest.mark.parametrize("fmt", ["txt", "csv"])
@pytest.mark.parametrize("rentals", MORE_CASES.values(), ids=MORE_CASES.keys())
def test_same_text_as_legacy(rentals, fmt):
    assert make_report(rentals, fmt=fmt) == legacy_make_report(rentals, fmt=fmt, totals={})


def test_pinned_csv_text():
    assert make_report(RENTALS, fmt="csv") == (
        "customer,item,days,total\nAvery,tent,2,36.00\nBlake,kayak,1,42.50\nAvery,stove,3,0.00\n")


def test_pinned_txt_text():
    assert make_report(RENTALS) == (
        "TRAILHEAD GEAR RENTALS - REPORT\n"
        "===============================\n"
        "Avery        tent        2 days  $   36.00\n"
        "Blake        kayak       1 days  $   42.50\n"
        "Avery        stove       3 days  $    0.00\n"
        "-------------------------------\n"
        "Avery        total $   36.00\n"
        "Blake        total $   42.50\n")


def test_unknown_format_returns_none():
    assert make_report(RENTALS, fmt="xml") is None
    assert legacy_make_report(RENTALS, fmt="xml", totals={}) is None


def test_writes_file_and_creates_folders(tmp_path):
    out = tmp_path / "reports" / "2027" / "r.txt"
    text = make_report(RENTALS, out=out)
    assert out.read_text() == text
    assert make_report(RENTALS, out=str(out)) == text          # a str path and an existing folder also work


def test_totals_are_not_shared_between_calls():
    """The bug the lab removes. The legacy function doubles Avery's total on the second call."""
    first = make_report(RENTALS)
    second = make_report(RENTALS)
    assert first == second
    assert "Avery        total $   36.00" in second
    assert "72.00" not in second


def test_legacy_function_still_shares_its_default():
    """Contrast: the same two calls on the legacy function. The shared default is cleared before and after."""
    shared = legacy_make_report.__defaults__[2]
    shared.clear()
    try:
        legacy_make_report(RENTALS)
        assert "Avery        total $   72.00" in legacy_make_report(RENTALS)
    finally:
        shared.clear()


def test_no_mutable_default_arguments():
    for value in make_report.__defaults__:
        assert not isinstance(value, (dict, list, set))


def test_caller_can_still_accumulate_on_purpose():
    running: dict[str, float] = {}
    make_report(RENTALS, totals=running)
    text = make_report(RENTALS, totals=running)
    assert running == {"Avery": 72.0, "Blake": 85.0}
    assert "Avery        total $   72.00" in text


def test_input_rows_are_not_modified():
    rows = [dict(r) for r in RENTALS]
    make_report(rows)
    assert rows == RENTALS


def test_unexpected_errors_are_no_longer_swallowed():
    """A bare except also hides KeyboardInterrupt and programming errors. The narrow handler does not."""
    class Explodes:
        def __float__(self):
            raise RuntimeError("bug in the caller's type")

    row = [{"customer": "Avery", "item": "tent", "days": 1, "total": Explodes()}]
    assert "0.00" in legacy_make_report(row, fmt="csv", totals={})     # legacy: silently zero
    with pytest.raises(RuntimeError):
        make_report(row, fmt="csv")


def test_small_functions_exist():
    for name in ("parse_total", "add_to_totals", "render_txt", "render_csv", "write_report"):
        assert callable(getattr(report_refactored, name))
