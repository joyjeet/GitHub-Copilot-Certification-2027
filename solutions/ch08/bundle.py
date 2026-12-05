"""Reference implementation for the Chapter 8 exercise (Trailhead Gear Rentals, fictional data).

This is ONE correct answer, written by hand for the course. What agent mode produces will look different;
what matters is that it passes the same tests and that you reviewed every edit.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from trailhead.pricing import PricingError, Quote, quote

BUNDLE_DISCOUNT = Decimal("0.05")   # three or more items rented together
BUNDLE_MIN_ITEMS = 3
CENT = Decimal("0.01")


@dataclass(frozen=True)
class BundleQuote:
    lines: tuple[Quote, ...]
    subtotal: Decimal
    bundle_discount: Decimal
    total: Decimal


def bundle_quote(items: list[str], start: date, end: date, member: bool = False) -> BundleQuote:
    """Price several items for the same dates. Three or more items get 5% off the summed totals."""
    if not items:
        raise PricingError("EMPTY_BUNDLE", "A bundle needs at least one item.")
    lines = tuple(quote(item, start, end, member) for item in items)
    subtotal = sum((line.total for line in lines), Decimal("0.00"))
    discount = Decimal("0.00")
    if len(lines) >= BUNDLE_MIN_ITEMS:
        discount = (subtotal * BUNDLE_DISCOUNT).quantize(CENT, rounding=ROUND_HALF_UP)
    return BundleQuote(lines=lines, subtotal=subtotal, bundle_discount=discount, total=subtotal - discount)
