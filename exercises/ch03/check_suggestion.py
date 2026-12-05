"""Run every case of contract/pricing_cases.json against the function under review and print one line per case.

    python exercises/ch03/check_suggestion.py                       # checks exercises/ch03/suggested_quote.py
    python exercises/ch03/check_suggestion.py path/to/your_file.py  # checks suggested_quote() in another file

Exit status 0 when every case passes, 1 otherwise. Standard library only.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "src" / "python"))

from trailhead.pricing import PricingError  # noqa: E402


def load(path: Path):
    spec = importlib.util.spec_from_file_location("function_under_review", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.suggested_quote


def run(func) -> list[tuple[str, bool, str]]:
    """Return (case name, passed, detail) for every case and error case in the contract."""
    contract = json.loads((REPO / "contract" / "pricing_cases.json").read_text())
    results = []
    for case in contract["cases"]:
        q = func(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
        got = (q.days, q.subtotal, q.discount, q.total)
        want = (case["days"], Decimal(case["subtotal"]), Decimal(case["discount"]), Decimal(case["total"]))
        detail = "" if got == want else f"discount {got[2]} total {got[3]}; contract expects discount {want[2]} total {want[3]}"
        results.append((case["name"], got == want, detail))
    for case in contract["errors"]:
        try:
            func(case["item"], date.fromisoformat(case["start"]), date.fromisoformat(case["end"]), case["member"])
            results.append((case["name"], False, f"no error raised; contract expects {case['code']}"))
        except PricingError as err:
            ok = err.code == case["code"]
            results.append((case["name"], ok, "" if ok else f"code {err.code}; contract expects {case['code']}"))
    return results


def main(argv: list[str]) -> int:
    path = Path(argv[1]).resolve() if len(argv) > 1 else HERE / "suggested_quote.py"
    results = run(load(path))
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ->  {detail}" if detail else ""))
    failed = sum(1 for _, ok, _ in results if not ok)
    print(f"{len(results) - failed} passed, {failed} failed ({path.name})")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
