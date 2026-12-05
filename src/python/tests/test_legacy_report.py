"""Characterization tests: they pin what legacy_report.make_report does TODAY, including its surprising
shared-default behaviour, so a refactoring can be checked against them."""
from trailhead.legacy_report import make_report

RENTALS = [
    {"customer": "Avery", "item": "tent", "days": 2, "total": "36.00"},
    {"customer": "Blake", "item": "kayak", "days": 1, "total": "42.50"},
    {"customer": "Avery", "item": "stove", "days": 3, "total": "oops"},
]


def test_csv_format():
    assert make_report(RENTALS, fmt="csv", totals={}) == (
        "customer,item,days,total\nAvery,tent,2,36.00\nBlake,kayak,1,42.50\nAvery,stove,3,0.00\n")


def test_txt_totals_per_customer():
    text = make_report(RENTALS, totals={})
    assert "Avery        total $   36.00" in text
    assert "Blake        total $   42.50" in text


def test_unknown_format_returns_none():
    assert make_report(RENTALS, fmt="xml", totals={}) is None


def test_writes_file(tmp_path):
    out = tmp_path / "reports" / "r.txt"
    text = make_report(RENTALS, out=str(out), totals={})
    assert out.read_text() == text


def test_default_totals_dictionary_is_shared_between_calls():
    """The bug the lab removes: the mutable default argument keeps totals from earlier calls."""
    shared = make_report.__defaults__[2]
    shared.clear()
    make_report(RENTALS)
    second = make_report(RENTALS)
    assert "Avery        total $   72.00" in second
    shared.clear()
