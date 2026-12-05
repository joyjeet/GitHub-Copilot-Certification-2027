# Chapter 10: the five planted defects in `exercises/ch10/loyalty.py`

Written by hand for the course. This is the reference list for the exercise, not Copilot output.
A Copilot review may report these in other words, report extra points, or miss some of them.

| # | Defect in the starter | Why it matters | Test that detects it |
|---|---|---|---|
| 1 | `round(float(quote.total))` | Money becomes a float and is rounded to the nearest unit; the rule says round down. 127.50 gives 128 instead of 127. | `test_points_round_down_not_to_nearest` |
| 2 | `quote.days > 7` | The weekly bonus must start at exactly 7 days. The same boundary is `>= 7` in `trailhead/pricing.py`. | `test_weekly_bonus_starts_at_exactly_seven_days` |
| 3 | `ledger=[]` as a default argument | The same list object is reused by every call, so results from earlier calls leak into later ones. | `test_award_points_does_not_remember_earlier_calls` |
| 4 | `except Exception: return 0` | Every error, including a programming error, is hidden and becomes "0 points". | `test_bad_input_is_not_silently_turned_into_zero_points` |
| 5 | `PARTNER_API_KEY = "..."` in source code | A credential-like value does not belong in a repository. Here it is a harmless placeholder and it is unused. | `test_no_credential_like_constant_in_the_module` |

Also worth a review comment, but not tested: the functions have no docstrings, and `award_points` has no type hints.

The fix in `solutions/ch10/loyalty.py` uses `Decimal.quantize(..., rounding=ROUND_DOWN)`, the `>=` boundary, a new
list per call, no blanket `except`, and no key constant.
