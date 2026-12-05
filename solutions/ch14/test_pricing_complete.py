"""Chapter 14 reference solution: the pricing tests that src/python/tests/test_pricing.py leaves out.

Every expected value was worked out by hand from the rules in trailhead/pricing.py and then checked
against contract/pricing_cases.json where the contract has the same case (see the last test).
Expected values are never copied from the function's own output: a test written that way can only
prove that the code does what the code does.
"""
import json
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import pytest

from trailhead.pricing import DAILY_RATES, MAX_RENTAL_DAYS, PricingError, Quote, late_fee, quote, rental_days

START = date(2027, 3, 1)
CONTRACT = json.loads((Path(__file__).resolve().parents[2] / "contract" / "pricing_cases.json").read_text())


def price(item: str, days: int, member: bool = False) -> Quote:
    return quote(item, START, START + timedelta(days=days), member)


# ---- weekly discount boundary: 6 days and 7 days --------------------------------------------------

def test_six_days_has_no_weekly_discount():
    q = price("tent", 6)
    assert (q.days, q.subtotal, q.discount, q.total) == (6, Decimal("108.00"), Decimal("0.00"), Decimal("108.00"))


def test_seven_days_gets_the_weekly_discount():
    q = price("tent", 7)
    assert (q.days, q.subtotal, q.discount, q.total) == (7, Decimal("126.00"), Decimal("18.90"), Decimal("107.10"))


def test_eight_days_keeps_the_weekly_discount():
    q = price("tent", 8)
    assert (q.subtotal, q.discount, q.total) == (Decimal("144.00"), Decimal("21.60"), Decimal("122.40"))


# ---- maximum length boundary: 30 days and 31 days -------------------------------------------------

def test_thirty_days_is_allowed():
    q = price("tent", 30)
    assert (q.days, q.subtotal, q.discount, q.total) == (30, Decimal("540.00"), Decimal("81.00"), Decimal("459.00"))


def test_thirty_one_days_is_too_long():
    with pytest.raises(PricingError) as err:
        price("tent", 31)
    assert err.value.code == "TOO_LONG"
    assert str(MAX_RENTAL_DAYS) in str(err.value)


# ---- minimum length boundary: 0 days and 1 day ----------------------------------------------------

def test_one_day_is_the_shortest_rental():
    assert price("backpack", 1).total == Decimal("9.00")


@pytest.mark.parametrize("days", [0, -1, -4])
def test_return_on_or_before_the_start_date_is_invalid(days):
    with pytest.raises(PricingError) as err:
        price("tent", days)
    assert err.value.code == "INVALID_DATES"


# ---- discounts do not stack -----------------------------------------------------------------------

def test_member_short_rental_gets_ten_percent():
    q = price("tent", 6, member=True)
    assert (q.discount, q.total) == (Decimal("10.80"), Decimal("97.20"))


def test_member_and_weekly_take_the_larger_discount_only():
    q = price("kayak", 10, member=True)
    assert q.subtotal == Decimal("425.00")
    assert q.discount == Decimal("63.75")                 # 15%, the larger one
    assert q.discount != Decimal("106.25")                # not 15% + 10%
    assert q.discount != Decimal("100.94")                # not 15% and then 10% of the rest
    assert q.total == Decimal("361.25")


def test_member_changes_nothing_once_the_weekly_discount_applies():
    assert price("kayak", 7, member=True) == price("kayak", 7, member=False)


# ---- rounding half up, to the cent ----------------------------------------------------------------

def test_discount_midpoint_rounds_up():
    # stove, 1 day, member: 6.25 * 0.10 = 0.625. Half up gives 0.63; banker's rounding would give 0.62.
    q = price("stove", 1, member=True)
    assert (q.subtotal, q.discount, q.total) == (Decimal("6.25"), Decimal("0.63"), Decimal("5.62"))


def test_discount_below_the_midpoint_rounds_down():
    # stove, 7 days: 43.75 * 0.15 = 6.5625, which rounds to 6.56.
    q = price("stove", 7)
    assert (q.subtotal, q.discount, q.total) == (Decimal("43.75"), Decimal("6.56"), Decimal("37.19"))


def test_money_values_are_decimals_with_two_places():
    q = price("stove", 7)
    for value in (q.subtotal, q.discount, q.total):
        assert isinstance(value, Decimal)
        assert value.as_tuple().exponent == -2


# ---- every error code -----------------------------------------------------------------------------

def test_unknown_item_code_and_message():
    with pytest.raises(PricingError) as err:
        price("canoe", 1)
    assert err.value.code == "UNKNOWN_ITEM"
    assert "canoe" in str(err.value)


def test_item_names_are_case_sensitive():
    with pytest.raises(PricingError) as err:
        price("Tent", 1)
    assert err.value.code == "UNKNOWN_ITEM"


def test_unknown_item_is_reported_before_invalid_dates():
    with pytest.raises(PricingError) as err:
        price("canoe", 0)
    assert err.value.code == "UNKNOWN_ITEM"


def test_pricing_error_is_a_value_error():
    with pytest.raises(ValueError):
        price("tent", 0)


def test_rental_days_does_not_charge_the_return_date():
    assert rental_days(date(2027, 3, 1), date(2027, 3, 2)) == 1
    assert rental_days(date(2027, 2, 27), date(2027, 3, 2)) == 3     # 2027 is not a leap year
    assert rental_days(date(2028, 2, 27), date(2028, 3, 2)) == 4     # 2028 is


# ---- late fees --------------------------------------------------------------------------------------

@pytest.mark.parametrize("item, days_late, expected", [
    ("tent", 0, "0.00"),        # returned on time
    ("tent", 1, "27.00"),       # 18.00 * 1.5
    ("tent", 2, "54.00"),
    ("kayak", 1, "63.75"),      # 42.50 * 1.5
    ("backpack", 3, "40.50"),   # 9.00 * 1.5 * 3
    ("stove", 1, "9.38"),       # 6.25 * 1.5 = 9.375, half up
    ("stove", 3, "28.13"),      # 28.125: half up gives 28.13, banker's rounding would give 28.12
])
def test_late_fee(item, days_late, expected):
    fee = late_fee(item, days_late)
    assert fee == Decimal(expected)
    assert fee.as_tuple().exponent == -2


def test_late_fee_rejects_negative_days():
    with pytest.raises(PricingError) as err:
        late_fee("tent", -1)
    assert err.value.code == "INVALID_DAYS"


def test_late_fee_rejects_unknown_item():
    with pytest.raises(PricingError) as err:
        late_fee("canoe", 1)
    assert err.value.code == "UNKNOWN_ITEM"


def test_late_fee_has_no_upper_limit_on_days():
    # Finding, not a bug fix: quote() limits a rental to 30 days, late_fee() has no limit.
    assert late_fee("tent", 45) == Decimal("1215.00")


# ---- properties that must hold for every valid input --------------------------------------------------

@pytest.mark.parametrize("member", [False, True])
@pytest.mark.parametrize("item", sorted(DAILY_RATES))
def test_invariants_for_every_item_and_length(item, member):
    for days in range(1, MAX_RENTAL_DAYS + 1):
        q = price(item, days, member)
        assert q.days == days
        assert q.subtotal == DAILY_RATES[item] * days
        assert q.total == q.subtotal - q.discount
        assert Decimal("0") <= q.discount <= q.subtotal * Decimal("0.15") + Decimal("0.01")
        if days < 7 and not member:
            assert q.discount == 0


# ---- the hand-written expectations above agree with the shared contract ---------------------------------

HAND_WRITTEN = {
    "six days: no weekly discount": ("tent", 6, False, "108.00", "0.00", "108.00"),
    "seven days: weekly discount": ("tent", 7, False, "126.00", "18.90", "107.10"),
    "member and weekly: only the larger discount applies": ("kayak", 10, True, "425.00", "63.75", "361.25"),
    "rounding half up": ("stove", 7, False, "43.75", "6.56", "37.19"),
}


@pytest.mark.parametrize("name", HAND_WRITTEN)
def test_hand_written_expectations_match_the_contract(name):
    case = next(c for c in CONTRACT["cases"] if c["name"] == name)
    item, days, member, subtotal, discount, total = HAND_WRITTEN[name]
    assert (case["item"], case["days"], case["member"]) == (item, days, member)
    assert (case["subtotal"], case["discount"], case["total"]) == (subtotal, discount, total)


def test_every_contract_error_code_is_covered_here():
    assert {c["code"] for c in CONTRACT["errors"]} == {"UNKNOWN_ITEM", "INVALID_DATES", "TOO_LONG"}
