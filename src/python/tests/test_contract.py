"""Both language implementations must agree with contract/pricing_cases.json."""
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from trailhead.pricing import PricingError, quote

CONTRACT = json.loads((Path(__file__).resolve().parents[3] / "contract" / "pricing_cases.json").read_text())


@pytest.mark.parametrize("case", CONTRACT["cases"], ids=lambda c: c["name"])
def test_case(case):
    q = quote(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
    assert q.days == case["days"]
    assert q.subtotal == Decimal(case["subtotal"])
    assert q.discount == Decimal(case["discount"])
    assert q.total == Decimal(case["total"])


@pytest.mark.parametrize("case", CONTRACT["errors"], ids=lambda c: c["name"])
def test_error(case):
    with pytest.raises(PricingError) as err:
        quote(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
    assert err.value.code == case["code"]
