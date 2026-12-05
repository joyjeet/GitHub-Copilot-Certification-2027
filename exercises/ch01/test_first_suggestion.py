"""Checks for the Chapter 1 exercise. Run from the repository root:  python -m pytest -q exercises/ch01"""
from datetime import date

import pytest

from trailhead.pricing import quote


@pytest.fixture(scope="module")
def describe_quote(load_exercise):
    return load_exercise("first_suggestion").describe_quote


def test_weekly_rental_uses_plural_days(describe_quote):
    q = quote("tent", date(2027, 3, 1), date(2027, 3, 8))
    assert describe_quote(q) == "tent x 7 days: 126.00 - 18.90 = 107.10"


def test_one_day_uses_singular_day(describe_quote):
    q = quote("kayak", date(2027, 3, 1), date(2027, 3, 2))
    assert describe_quote(q) == "kayak x 1 day: 42.50 - 0.00 = 42.50"


def test_member_discount_keeps_two_decimals(describe_quote):
    q = quote("stove", date(2027, 3, 1), date(2027, 3, 3), member=True)
    assert describe_quote(q) == "stove x 2 days: 12.50 - 1.25 = 11.25"
