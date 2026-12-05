"""Checks loyalty.py against the intended rules. The starter in exercises/ch10 fails on purpose.

Each test names the planted defect it detects, so you can compare it with what Copilot code review reported.
"""
from datetime import date
from decimal import Decimal

from trailhead.pricing import quote

START = date(2027, 3, 1)


def test_points_round_down_not_to_nearest(loyalty):
    q = quote("kayak", START, date(2027, 3, 4))                 # total 127.50
    assert q.total == Decimal("127.50")
    assert loyalty.loyalty_points(q) == 127                     # defect 1: round(float()) gives 128


def test_members_earn_double_base_points(loyalty):
    q = quote("stove", START, date(2027, 3, 3), member=True)    # total 11.25
    assert loyalty.loyalty_points(q, member=True) == 22


def test_weekly_bonus_starts_at_exactly_seven_days(loyalty):
    q = quote("tent", START, date(2027, 3, 8))                  # 7 days, total 107.10
    assert loyalty.loyalty_points(q) == 157                     # defect 2: `> 7` misses the boundary


def test_weekly_bonus_is_not_doubled_for_members(loyalty):
    q = quote("tent", START, date(2027, 3, 8), member=True)     # 7 days, total 107.10
    assert loyalty.loyalty_points(q, member=True) == 264        # 107 * 2 + 50


def test_award_points_does_not_remember_earlier_calls(loyalty):
    q = quote("tent", START, date(2027, 3, 2))                  # total 18.00
    assert loyalty.award_points([q]) == [18]
    assert loyalty.award_points([q]) == [18]                    # defect 3: a mutable default list keeps growing


def test_bad_input_is_not_silently_turned_into_zero_points(loyalty):
    try:
        result = loyalty.loyalty_points(None)
    except (AttributeError, TypeError):
        return
    raise AssertionError(f"loyalty_points(None) returned {result!r} instead of raising")   # defect 4: except Exception


def test_no_credential_like_constant_in_the_module(loyalty):
    assert not hasattr(loyalty, "PARTNER_API_KEY")              # defect 5: a key-like value in source code
