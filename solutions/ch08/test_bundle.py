"""Stop condition for the Chapter 8 agent-mode lab: bundle_quote and format_receipt must satisfy these tests.

Expected values were calculated by hand from the daily rates in src/python/trailhead/pricing.py.
"""
from datetime import date
from decimal import Decimal

import pytest

from trailhead.pricing import PricingError

START = date(2027, 3, 1)


def test_two_items_get_no_bundle_discount(bundle_quote):
    b = bundle_quote(["tent", "stove"], START, date(2027, 3, 4))
    assert [line.item for line in b.lines] == ["tent", "stove"]
    assert (b.subtotal, b.bundle_discount, b.total) == (Decimal("72.75"), Decimal("0.00"), Decimal("72.75"))


def test_three_items_get_five_percent_off(bundle_quote):
    b = bundle_quote(["tent", "kayak", "stove"], START, date(2027, 3, 4))
    assert b.subtotal == Decimal("200.25")
    assert b.bundle_discount == Decimal("10.01")        # 10.0125 rounds half up to 10.01
    assert b.total == Decimal("190.24")


def test_bundle_discount_rounds_half_up(bundle_quote):
    b = bundle_quote(["stove", "stove", "stove"], START, date(2027, 3, 3))
    assert b.subtotal == Decimal("37.50")
    assert b.bundle_discount == Decimal("1.88")          # 1.875 rounds half up, not to even
    assert b.total == Decimal("35.62")


def test_item_discounts_apply_before_the_bundle_discount(bundle_quote):
    b = bundle_quote(["tent", "kayak", "backpack"], START, date(2027, 3, 8), member=True)
    assert [line.total for line in b.lines] == [Decimal("107.10"), Decimal("252.87"), Decimal("53.55")]
    assert (b.subtotal, b.bundle_discount, b.total) == (Decimal("413.52"), Decimal("20.68"), Decimal("392.84"))


def test_money_is_decimal_with_two_places(bundle_quote):
    b = bundle_quote(["tent", "kayak", "stove"], START, date(2027, 3, 4))
    for value in (b.subtotal, b.bundle_discount, b.total):
        assert isinstance(value, Decimal), "money must be a Decimal, not a float"
        assert value.as_tuple().exponent == -2


def test_empty_bundle_is_rejected(bundle_quote):
    with pytest.raises(PricingError) as err:
        bundle_quote([], START, date(2027, 3, 4))
    assert err.value.code == "EMPTY_BUNDLE"


def test_item_errors_keep_their_code(bundle_quote):
    with pytest.raises(PricingError) as err:
        bundle_quote(["tent", "canoe"], START, date(2027, 3, 4))
    assert err.value.code == "UNKNOWN_ITEM"


def test_receipt_without_bundle_discount(bundle_quote, format_receipt):
    lines = format_receipt(bundle_quote(["tent", "stove"], START, date(2027, 3, 4)))
    assert lines == ["tent x 3 days: 54.00", "stove x 3 days: 18.75", "Total: 72.75"]


def test_receipt_with_bundle_discount(bundle_quote, format_receipt):
    lines = format_receipt(bundle_quote(["tent", "kayak", "stove"], START, date(2027, 3, 4)))
    assert lines == [
        "tent x 3 days: 54.00",
        "kayak x 3 days: 127.50",
        "stove x 3 days: 18.75",
        "Bundle discount: -10.01",
        "Total: 190.24",
    ]
