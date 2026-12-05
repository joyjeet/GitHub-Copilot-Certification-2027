"""Checks for the Chapter 4 exercise. Run from the repository root:  python -m pytest -q exercises/ch04"""
from datetime import date
from decimal import Decimal

import pytest

from trailhead.pricing import quote

START = date(2027, 3, 1)


def _q(item: str, days: int, member: bool = False):
    return quote(item, START, date.fromordinal(START.toordinal() + days), member=member)


@pytest.fixture(scope="module")
def summarize(load_exercise):
    return load_exercise("rental_summary").summarize


def test_single_quote_is_counted(summarize):
    result = summarize([_q("tent", 2)])
    assert result["count"] == 1
    assert result["total_days"] == 2
    assert result["revenue"] == Decimal("36.00")


def test_revenue_is_the_sum_of_totals_after_discount(summarize):
    result = summarize([_q("tent", 7), _q("stove", 2, member=True)])
    assert result["revenue"] == Decimal("107.10") + Decimal("11.25")


def test_average_days_has_one_decimal(summarize):
    result = summarize([_q("tent", 1), _q("kayak", 2), _q("stove", 2)])
    assert result["total_days"] == 5
    assert result["average_days"] == 1.7


def test_first_quote_wins_a_tie_for_longest(summarize):
    result = summarize([_q("kayak", 3), _q("tent", 3), _q("stove", 1)])
    assert result["longest_item"] == "kayak"


def test_empty_list_returns_zeroes(summarize):
    assert summarize([]) == {
        "count": 0,
        "total_days": 0,
        "revenue": Decimal("0"),
        "average_days": 0.0,
        "longest_item": None,
    }
