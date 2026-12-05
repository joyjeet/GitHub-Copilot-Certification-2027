"""Capstone checks: an implementation of settle_late_return must agree with capstone/late_return_cases.json.

Run from the repository root:
    python -m pytest -q solutions/ch18                              # the reference solution
    python -m pytest -q solutions/ch18 --impl src/python/trailhead  # your own late_returns.py
"""
import dataclasses
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from trailhead.pricing import DAILY_RATES, PricingError, late_fee, quote

REPO = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((REPO / "capstone" / "late_return_cases.json").read_text())


def _settle(module, case):
    return module.settle_late_return(
        case["item"],
        date.fromisoformat(case["start"]),
        date.fromisoformat(case["due"]),
        date.fromisoformat(case["returned"]),
        case["member"],
    )


@pytest.mark.parametrize("case", CONTRACT["cases"], ids=lambda c: c["name"])
def test_case_matches_contract(late_returns, case):
    result = _settle(late_returns, case)
    assert result.item == case["item"]
    assert result.days_late == case["days_late"]
    assert result.chargeable_days == case["chargeable_days"]
    assert result.fee == Decimal(case["fee"])
    assert result.capped is case["capped"]
    assert result.rental_total == Decimal(case["rental_total"])
    assert result.total_due == Decimal(case["total_due"])


@pytest.mark.parametrize("case", CONTRACT["errors"], ids=lambda c: c["name"])
def test_error_code_matches_contract(late_returns, case):
    with pytest.raises(PricingError) as err:
        _settle(late_returns, case)
    assert err.value.code == case["code"]


def test_money_is_decimal_with_two_places(late_returns):
    result = _settle(late_returns, CONTRACT["cases"][5])
    for value in (result.fee, result.rental_total, result.total_due):
        assert isinstance(value, Decimal)
        assert value.as_tuple().exponent == -2


def test_result_is_immutable(late_returns):
    result = _settle(late_returns, CONTRACT["cases"][0])
    with pytest.raises((dataclasses.FrozenInstanceError, AttributeError, TypeError)):
        result.fee = Decimal("0.00")


def test_contract_cases_are_consistent_with_the_existing_pricing_rules():
    """A data check that needs no implementation: the capstone cases agree with quote() and late_fee()."""
    rules = CONTRACT["rules"]
    for case in CONTRACT["cases"]:
        rental = quote(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["due"]), case["member"])
        assert Decimal(case["rental_total"]) == rental.total, case["name"]
        assert Decimal(case["total_due"]) == Decimal(case["rental_total"]) + Decimal(case["fee"]), case["name"]
        cap = DAILY_RATES[case["item"]] * rules["late_fee_cap_daily_rates"]
        uncapped = late_fee(case["item"], case["chargeable_days"])
        assert Decimal(case["fee"]) == min(uncapped, cap), case["name"]
        assert case["capped"] is (uncapped > cap), case["name"]
        grace = rules["member_grace_days"] if case["member"] else 0
        assert case["chargeable_days"] == max(0, case["days_late"] - grace), case["name"]

