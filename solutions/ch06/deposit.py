"""Reference implementation for the Chapter 6 exercise (written by hand for the course).

It follows the conventions of src/python/trailhead/pricing.py: Decimal money rounded half up to cents
and PricingError with a stable code. A Copilot suggestion will differ in wording.
"""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal

from trailhead.pricing import DAILY_RATES, PricingError

DEPOSIT_MULTIPLIER = Decimal("2")
CENT = Decimal("0.01")


def deposit(item: str) -> Decimal:
    """Refundable deposit for one item: two times its daily rate."""
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    return (DAILY_RATES[item] * DEPOSIT_MULTIPLIER).quantize(CENT, rounding=ROUND_HALF_UP)
