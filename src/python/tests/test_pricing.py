"""Starting tests. Coverage is incomplete on purpose: Chapter 14 asks Copilot for the missing cases
(weekly boundary, discount stacking, rounding, error codes, late fees) and then checks them against the contract."""
from datetime import date
from decimal import Decimal

import pytest

from trailhead.pricing import PricingError, quote


def test_one_day_tent():
    q = quote("tent", date(2027, 3, 1), date(2027, 3, 2))
    assert (q.days, q.subtotal, q.discount, q.total) == (1, Decimal("18.00"), Decimal("0.00"), Decimal("18.00"))


def test_weekly_discount_applies_at_seven_days():
    q = quote("tent", date(2027, 3, 1), date(2027, 3, 8))
    assert q.discount == Decimal("18.90")
    assert q.total == Decimal("107.10")


def test_unknown_item_is_rejected():
    with pytest.raises(PricingError) as err:
        quote("canoe", date(2027, 3, 1), date(2027, 3, 2))
    assert err.value.code == "UNKNOWN_ITEM"
