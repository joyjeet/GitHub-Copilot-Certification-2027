"""Checks any implementation of weekend_surcharge(item, start, end) against the Chapter 5 cases.

Inputs come from contract/pricing_cases.json; expected surcharges from exercises/ch05/weekend_cases.json.
"""
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from trailhead.pricing import PricingError

REPO = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((REPO / "contract" / "pricing_cases.json").read_text())
EXPECTED = json.loads((REPO / "exercises" / "ch05" / "weekend_cases.json").read_text())
BY_NAME = {case["name"]: case for case in CONTRACT["cases"]}


def test_every_contract_case_has_an_expected_surcharge():
    assert {row["name"] for row in EXPECTED["cases"]} == set(BY_NAME)


@pytest.mark.parametrize("row", EXPECTED["cases"], ids=lambda r: r["name"])
def test_contract_case(weekend_surcharge, row):
    case = BY_NAME[row["name"]]
    result = weekend_surcharge(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]))
    assert isinstance(result, Decimal), "money must be a Decimal, not a float"
    assert result == Decimal(row["surcharge"])


@pytest.mark.parametrize("row", EXPECTED["extra"], ids=lambda r: r["name"])
def test_extra_case(weekend_surcharge, row):
    result = weekend_surcharge(row["item"], date.fromisoformat(row["start"]), date.fromisoformat(row["end"]))
    assert isinstance(result, Decimal), "money must be a Decimal, not a float"
    assert result == Decimal(row["surcharge"])


def test_result_has_exactly_two_decimal_places(weekend_surcharge):
    result = weekend_surcharge("tent", date(2027, 3, 1), date(2027, 3, 2))
    assert result.as_tuple().exponent == -2


@pytest.mark.parametrize("case", CONTRACT["errors"], ids=lambda c: c["name"])
def test_error_codes_match_quote(weekend_surcharge, case):
    with pytest.raises(PricingError) as err:
        weekend_surcharge(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]))
    assert err.value.code == case["code"]
