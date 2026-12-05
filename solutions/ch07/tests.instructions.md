---
applyTo: "**/test_*.py"
---
# Python test conventions for Trailhead Gear Rentals

- Write tests with pytest. Test one behaviour per test and name it `test_<behaviour>_<condition>`.
- Build dates with `date(2027, 3, 1)` style literals. Never use today's date in a test.
- Compare money as `Decimal("107.10")`, created from a string. Never compare money as a float.
- Take expected amounts from `contract/pricing_cases.json` when a matching case exists.
- Check an error by its code: `with pytest.raises(PricingError) as err`, then assert `err.value.code`.
- Never delete or weaken an assertion to make a test pass. Report the failure instead.
- Run `python -m pytest -q` from `src/python` after every change to a test.
