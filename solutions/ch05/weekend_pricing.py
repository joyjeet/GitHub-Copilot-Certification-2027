"""Reference implementation for the Chapter 5 exercise (Trailhead Gear Rentals, fictional data).

This is ONE correct answer, written by hand for the course. A Copilot response will look different;
what matters is that it passes the same test.
"""
from __future__ import annotations

from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

from trailhead.pricing import DAILY_RATES, PricingError, rental_days

WEEKEND_SURCHARGE_RATE = Decimal("0.25")   # of the daily rate, per charged weekend day
CENT = Decimal("0.01")


def weekend_days(start: date, end: date) -> int:
    """Number of charged days that are a Saturday or a Sunday. The return date is not charged."""
    days = rental_days(start, end)          # raises INVALID_DATES or TOO_LONG
    return sum(1 for n in range(days) if (start + timedelta(days=n)).weekday() >= 5)


def weekend_surcharge(item: str, start: date, end: date) -> Decimal:
    """Surcharge for a rental: 25% of the daily rate for each charged Saturday or Sunday.

    Returns a Decimal rounded half up to cents. Raises PricingError with code UNKNOWN_ITEM,
    INVALID_DATES or TOO_LONG, in that order of checking, exactly like `quote`.
    """
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    count = weekend_days(start, end)
    return (DAILY_RATES[item] * WEEKEND_SURCHARGE_RATE * count).quantize(CENT, rounding=ROUND_HALF_UP)
