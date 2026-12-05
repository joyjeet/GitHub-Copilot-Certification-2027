# Chapter 3: what was verified

Run on 2026-12-04, macOS (Darwin x86_64), Python 3.15.2, pytest 9.2.0.

## The proof (from the repository root)
Command:
```
python -m pytest -q -p no:cacheprovider solutions/ch03
```
Last lines of the real output:
```
..................                                                       [100%]
18 passed in 0.08s
```
What the 18 tests assert: `suggested_quote_wrong.py` fails exactly one contract case, named
`member and weekly: only the larger discount applies` (it returns discount 106.25 and total 318.75; the contract
expects 63.75 and 361.25); it still passes the other six value cases, all four error cases and the same three checks
as `src/python/tests/test_pricing.py`; the exercise copy has the same defect; `trailhead.pricing.quote` and
`suggested_quote_fixed.py` pass every case; the checker script reports the same result.

## The learner's script (from the repository root)
```
python exercises/ch03/check_suggestion.py
PASS  one day tent
PASS  three day kayak
PASS  six days: no weekly discount
PASS  seven days: weekly discount
PASS  member, short rental
FAIL  member and weekly: only the larger discount applies  ->  discount 106.25 total 318.75; contract expects discount 63.75 total 361.25
PASS  rounding half up
PASS  unknown item
PASS  end before start
PASS  zero days
PASS  too long
10 passed, 1 failed (suggested_quote.py)
```
Exit status 1 (intended: one case fails).
```
python exercises/ch03/check_suggestion.py solutions/ch03/suggested_quote_fixed.py
...
11 passed, 0 failed (suggested_quote_fixed.py)
```
Exit status 0.

## Baseline of the sample application (from src/python)
```
python -m pytest -q                          ->  23 passed
python -m pytest -q tests/test_contract.py   ->  11 passed
python -m pytest -q tests/test_pricing.py    ->  3 passed
```

## Not verified here
- The optional product steps (asking Copilot Chat to explain the function, opening the setting "Suggestions
  matching public code", the feedback buttons) need the product and were not run for this package.
- `suggested_quote.py` / `suggested_quote_wrong.py` were written by the course author to play the role of an AI
  suggestion. They are not recorded GitHub Copilot output.
- The C# implementation was not part of this exercise and was not run for this chapter.
