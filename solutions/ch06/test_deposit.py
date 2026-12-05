"""Checks that a deposit(item) function follows the conventions of trailhead/pricing.py.

A suggestion steered by the decoy file (float money, -1 for unknown items) fails these tests.
"""
from decimal import Decimal

import pytest

from trailhead.pricing import DAILY_RATES, PricingError


@pytest.mark.parametrize("item, expected", [("tent", "36.00"), ("kayak", "85.00"), ("stove", "12.50"), ("backpack", "18.00")])
def test_deposit_is_twice_the_daily_rate(deposit, item, expected):
    result = deposit(item)
    assert isinstance(result, Decimal), "money must be a Decimal, not a float"
    assert result == Decimal(expected)
    assert result.as_tuple().exponent == -2


def test_every_rated_item_has_a_deposit(deposit):
    assert all(deposit(item) == DAILY_RATES[item] * 2 for item in DAILY_RATES)


def test_unknown_item_raises_the_stable_error_code(deposit):
    with pytest.raises(PricingError) as err:
        deposit("canoe")
    assert err.value.code == "UNKNOWN_ITEM"
