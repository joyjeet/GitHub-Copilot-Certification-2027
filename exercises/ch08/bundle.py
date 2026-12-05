"""Chapter 8 starter (file 1 of 2): price several items rented together.

Ask Copilot agent mode to implement this file and receipt.py, and give it the stop condition from the
repository root:

    python -m pytest -q solutions/ch08 --impl exercises/ch08

Rules (Trailhead Gear Rentals is fictional):
- Every item is priced with trailhead.pricing.quote for the same dates and member flag.
- subtotal is the sum of the item totals.
- A bundle of three or more items gets a bundle discount of 5% of the subtotal, rounded half up to cents.
- total is subtotal minus bundle_discount.
- An empty list raises PricingError with the code EMPTY_BUNDLE. Other errors come from quote unchanged.
- Money is Decimal, never float.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from trailhead.pricing import Quote


@dataclass(frozen=True)
class BundleQuote:
    lines: tuple[Quote, ...]
    subtotal: Decimal
    bundle_discount: Decimal
    total: Decimal


def bundle_quote(items: list[str], start: date, end: date, member: bool = False) -> BundleQuote:
    raise NotImplementedError("Chapter 8: let agent mode implement this, then review every edit.")
