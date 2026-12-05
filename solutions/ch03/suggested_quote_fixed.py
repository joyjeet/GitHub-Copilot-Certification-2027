"""SOLUTION (Chapter 3): the suggestion after review. Only the discount rule changed: the larger rate applies."""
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
    """Price a rental. Discounts do not stack: the larger of the weekly and member discount applies."""
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    days = rental_days(start, end)
    subtotal = (DAILY_RATES[item] * days).quantize(CENT, rounding=ROUND_HALF_UP)
    rate = Decimal("0")
    if days >= 7:
        rate = WEEKLY_DISCOUNT
    if member:
        rate = max(rate, MEMBER_DISCOUNT)
    discount = (subtotal * rate).quantize(CENT, rounding=ROUND_HALF_UP)
    return Quote(item=item, days=days, subtotal=subtotal, discount=discount, total=subtotal - discount)
