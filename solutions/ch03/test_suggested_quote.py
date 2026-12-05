"""Chapter 3 proof: the stacked-discount suggestion fails one NAMED contract case, the real rule passes all.

Run from the repository root:
    python -m pytest -q -p no:cacheprovider solutions/ch03
"""
import importlib.util
import json
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from trailhead.pricing import PricingError, quote

REPO = Path(__file__).resolve().parents[2]
CONTRACT = json.loads((REPO / "contract" / "pricing_cases.json").read_text())
STACKING_CASE = "member and weekly: only the larger discount applies"


def _load(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


wrong = _load(REPO / "solutions" / "ch03" / "suggested_quote_wrong.py").suggested_quote
exercise_copy = _load(REPO / "exercises" / "ch03" / "suggested_quote.py").suggested_quote
fixed = _load(REPO / "solutions" / "ch03" / "suggested_quote_fixed.py").suggested_quote
checker = _load(REPO / "exercises" / "ch03" / "check_suggestion.py")


def _matches(func, case) -> bool:
    q = func(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
    return (q.days, q.subtotal, q.discount, q.total) == (
        case["days"], Decimal(case["subtotal"]), Decimal(case["discount"]), Decimal(case["total"]))


def _failing_names(func) -> list[str]:
    return [c["name"] for c in CONTRACT["cases"] if not _matches(func, c)]


def test_wrong_suggestion_fails_exactly_the_stacking_case():
    assert _failing_names(wrong) == [STACKING_CASE]


def test_wrong_suggestion_returns_the_stacked_discount():
    q = wrong("kayak", date(2027, 3, 1), date(2027, 3, 11), member=True)
    assert (q.subtotal, q.discount, q.total) == (Decimal("425.00"), Decimal("106.25"), Decimal("318.75"))


def test_contract_expects_only_the_larger_discount():
    case = next(c for c in CONTRACT["cases"] if c["name"] == STACKING_CASE)
    assert (case["discount"], case["total"]) == ("63.75", "361.25")


@pytest.mark.parametrize("case", [c for c in CONTRACT["cases"] if c["name"] != STACKING_CASE], ids=lambda c: c["name"])
def test_wrong_suggestion_still_passes_the_other_contract_cases(case):
    """Why the defect is easy to miss: six of the seven value cases agree with the contract."""
    assert _matches(wrong, case)


@pytest.mark.parametrize("case", CONTRACT["errors"], ids=lambda c: c["name"])
def test_wrong_suggestion_passes_every_error_case(case):
    with pytest.raises(PricingError) as err:
        wrong(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
    assert err.value.code == case["code"]


def test_wrong_suggestion_passes_the_three_starting_unit_tests():
    """The same checks as src/python/tests/test_pricing.py: all three pass, so they do not catch the defect."""
    q = wrong("tent", date(2027, 3, 1), date(2027, 3, 2))
    assert (q.days, q.subtotal, q.discount, q.total) == (1, Decimal("18.00"), Decimal("0.00"), Decimal("18.00"))
    q = wrong("tent", date(2027, 3, 1), date(2027, 3, 8))
    assert (q.discount, q.total) == (Decimal("18.90"), Decimal("107.10"))
    with pytest.raises(PricingError) as err:
        wrong("canoe", date(2027, 3, 1), date(2027, 3, 2))
    assert err.value.code == "UNKNOWN_ITEM"


def test_exercise_copy_has_the_same_defect():
    assert _failing_names(exercise_copy) == [STACKING_CASE]


@pytest.mark.parametrize("func", [quote, fixed], ids=["trailhead.pricing.quote", "suggested_quote_fixed"])
def test_real_and_fixed_versions_pass_every_contract_case(func):
    assert _failing_names(func) == []
    for case in CONTRACT["errors"]:
        with pytest.raises(PricingError) as err:
            func(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
        assert err.value.code == case["code"]


def test_checker_script_reports_one_failure_for_the_wrong_version_and_none_for_the_fixed_one():
    assert [name for name, ok, _ in checker.run(wrong) if not ok] == [STACKING_CASE]
    assert all(ok for _, ok, _ in checker.run(fixed))
