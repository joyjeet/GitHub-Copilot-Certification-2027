"""Rental pricing rules for Trailhead Gear Rentals (fictional company, synthetic data).

The same rules are implemented in C# (src/dotnet/Trailhead.Rentals/Pricing.cs). Both implementations are checked
against contract/pricing_cases.json.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

DAILY_RATES: dict[str, Decimal] = {
    "tent": Decimal("18.00"),
    "kayak": Decimal("42.50"),
    "stove": Decimal("6.25"),
    "backpack": Decimal("9.00"),
}
WEEKLY_DISCOUNT = Decimal("0.15")   # rentals of 7 days or more
MEMBER_DISCOUNT = Decimal("0.10")   # members, any length
MAX_RENTAL_DAYS = 30
LATE_FEE_MULTIPLIER = Decimal("1.5")
CENT = Decimal("0.01")


class PricingError(ValueError):
    """A pricing rule was violated. `code` is stable; `message` is for people."""

    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class Quote:
    item: str
    days: int
    subtotal: Decimal
    discount: Decimal
    total: Decimal


def _money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def rental_days(start: date, end: date) -> int:
    """Number of charged days. The end date is the return date and is not charged."""
    days = (end - start).days
    if days < 1:
        raise PricingError("INVALID_DATES", "The return date must be after the start date.")
    if days > MAX_RENTAL_DAYS:
        raise PricingError("TOO_LONG", f"Rentals are limited to {MAX_RENTAL_DAYS} days.")
    return days


def quote(item: str, start: date, end: date, member: bool = False) -> Quote:
    """Price a rental. Discounts do not stack: the larger of the weekly and member discount applies."""
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    days = rental_days(start, end)
    subtotal = _money(DAILY_RATES[item] * days)
    rate = Decimal("0")
    if days >= 7:
        rate = WEEKLY_DISCOUNT
    if member:
        rate = max(rate, MEMBER_DISCOUNT)
    discount = _money(subtotal * rate)
    return Quote(item=item, days=days, subtotal=subtotal, discount=discount, total=subtotal - discount)


def late_fee(item: str, days_late: int) -> Decimal:
    """Fee for a late return: 1.5 times the daily rate for each late day."""
    if item not in DAILY_RATES:
        raise PricingError("UNKNOWN_ITEM", f"Unknown item: {item!r}.")
    if days_late < 0:
        raise PricingError("INVALID_DAYS", "days_late cannot be negative.")
    return _money(DAILY_RATES[item] * LATE_FEE_MULTIPLIER * days_late)
