---
applyTo: "**/*.py"
---
# Python conventions for Trailhead Gear Rentals

- Target Python 3.11 or later. Start each module with `from __future__ import annotations`.
- Add type hints to every function signature and a one-line docstring to every public function.
- Use `decimal.Decimal` for money, created from strings such as `Decimal("18.00")`. Never use `float` for money.
- Round with `quantize(CENT, rounding=ROUND_HALF_UP)`, as `_money` does in `src/python/trailhead/pricing.py`.
- Report a broken pricing rule by raising `PricingError(code, message)`. Do not raise a bare `ValueError`.
- Keep the package free of third-party dependencies. Only the tests may import `pytest`.
- Write tests with pytest: one behaviour per test, named `test_<behaviour>_<condition>`.
- Check an error by its code: `with pytest.raises(PricingError) as err`, then assert `err.value.code`.
- After a change, run `python -m pytest -q` from `src/python`.
