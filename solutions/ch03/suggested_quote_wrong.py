"""SOLUTION REFERENCE (Chapter 3): the deliberately WRONG "AI-suggested" quote function.

Written by the course author to play the role of an AI suggestion; it is not a recorded GitHub Copilot response.
The body is the same as exercises/ch03/suggested_quote.py. The defect: the two discount rates are ADDED
("stacked"), but the business rule says discounts do not stack and only the larger one applies
(src/python/trailhead/pricing.py, lines 62-66). test_suggested_quote.py proves which contract case catches it.
Never copy this function into application code.
"""
from __future__ import annotations

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from trailhead.pricing import (
    DAILY_RATES,
    MEMBER_DISCOUNT,
    WEEKLY_DISCOUNT,
    PricingError,
    Quote,
    rental_days,
)

CENT = Decimal("0.01")


def suggested_quote(item: str, start: date, end: date, member: bool = False) -> Quote:
    """Price a rental. Weekly rentals get 15% off and members get 10% off."""
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    days = rental_days(start, end)
    subtotal = (DAILY_RATES[item] * days).quantize(CENT, rounding=ROUND_HALF_UP)
    rate = Decimal("0")
    if days >= 7:
        rate += WEEKLY_DISCOUNT
    if member:
        rate += MEMBER_DISCOUNT
    discount = (subtotal * rate).quantize(CENT, rounding=ROUND_HALF_UP)
    return Quote(item=item, days=days, subtotal=subtotal, discount=discount, total=subtotal - discount)
