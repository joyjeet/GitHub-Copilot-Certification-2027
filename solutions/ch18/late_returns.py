"""Late-return settlement for Trailhead Gear Rentals (fictional company, synthetic data).

Capstone reference solution. It was written by hand for the course; it is not GitHub Copilot output.
The rules are in capstone/README.md and the cases in capstone/late_return_cases.json. The same rules are
implemented in C# in solutions/ch18/dotnet/LateReturns.cs.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from trailhead.pricing import CENT, DAILY_RATES, PricingError, late_fee, quote

LATE_FEE_CAP_DAILY_RATES = 10   # a late fee is never more than 10 daily rates of the item
MEMBER_GRACE_DAYS = 1           # a member's first late day is not charged


@dataclass(frozen=True)
class LateReturn:
    """What the customer owes when an item comes back."""

    item: str
    days_late: int
    chargeable_days: int
    fee: Decimal
    capped: bool
    rental_total: Decimal
    total_due: Decimal


def settle_late_return(item: str, start: date, due: date, returned: date, member: bool = False) -> LateReturn:
    """Settle a rental on return: the rental total plus a capped late fee. Discounts never reduce the fee."""
    rental = quote(item, start, due, member)    # UNKNOWN_ITEM first, then INVALID_DATES or TOO_LONG
    if returned < start:
        raise PricingError("INVALID_DATES", "An item cannot be returned before the rental starts.")
    days_late = max(0, (returned - due).days)
    chargeable_days = max(0, days_late - (MEMBER_GRACE_DAYS if member else 0))
    uncapped = late_fee(item, chargeable_days)  # rounds once, after multiplying by the number of days
    cap = (DAILY_RATES[item] * LATE_FEE_CAP_DAILY_RATES).quantize(CENT, rounding=ROUND_HALF_UP)
    fee = min(uncapped, cap)
    return LateReturn(
        item=item,
        days_late=days_late,
        chargeable_days=chargeable_days,
        fee=fee,
        capped=uncapped > cap,
        rental_total=rental.total,
        total_due=rental.total + fee,
    )
