"""EXERCISE FILE (Chapter 3): an "AI-suggested" quote function that is PLAUSIBLE BUT WRONG.

This file was written by the course author to play the role of a suggestion you received from an AI assistant.
It is not a recorded GitHub Copilot response. Your task (see README.md in this folder) is to validate it against
the shared pricing contract before you would accept it. Do not import it from application code.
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
