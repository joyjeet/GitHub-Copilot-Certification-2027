"""Reference fix for the Chapter 10 exercise (Trailhead Gear Rentals, fictional data).

This is ONE correct answer, written by hand for the course. See REVIEW_NOTES.md for the defects it removes.
"""
from __future__ import annotations

from collections.abc import Iterable
from decimal import ROUND_DOWN, Decimal

from trailhead.pricing import Quote

WEEKLY_BONUS = 50
WEEKLY_BONUS_MIN_DAYS = 7


def loyalty_points(quote: Quote, member: bool = False) -> int:
    """Points for one rental: 1 per whole currency unit (rounded down), doubled for members, plus a weekly bonus."""
    base = int(quote.total.quantize(Decimal("1"), rounding=ROUND_DOWN))
    if member:
        base *= 2
    if quote.days >= WEEKLY_BONUS_MIN_DAYS:
        base += WEEKLY_BONUS
    return base


def award_points(quotes: Iterable[Quote], member: bool = False) -> list[int]:
    """Points for each quote, in order, in a new list."""
    return [loyalty_points(q, member) for q in quotes]
