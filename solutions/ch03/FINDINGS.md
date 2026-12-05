# Model answer: validating the suggested quote function

All numbers below come from runs on 2026-12-04 (see `VERIFIED.md`).

## 1. Prediction
The contract has one case where both discounts could apply: a member (10%) renting for 10 days (weekly, 15%).
A function that adds the rates gives 25%, so that case should fail. Every other case has at most one discount.

## 2. Result of `python exercises/ch03/check_suggestion.py`
`10 passed, 1 failed (suggested_quote.py)`, exit status 1.

## 3. Findings

| Failing contract case (exact name) | What the function returned | What the contract expects | The line that causes it | The rule it breaks |
|---|---|---|---|---|
| `member and weekly: only the larger discount applies` | discount 106.25, total 318.75 (25% of 425.00) | discount 63.75, total 361.25 (15% of 425.00) | `rate += WEEKLY_DISCOUNT` followed by `rate += MEMBER_DISCOUNT` (lines 32 and 34 of `suggested_quote.py`) | "Discounts do not stack: the larger of the weekly and member discount applies" (`pricing.py` line 57; implemented on lines 62-66) |

The customer would be undercharged by 42.50 on that rental. A wrong price in the customer's favour is still a defect.

## 4. The fix
Two changed lines (`solutions/ch03/suggested_quote_fixed.py`):

```python
    if days >= 7:
        rate = WEEKLY_DISCOUNT
    if member:
        rate = max(rate, MEMBER_DISCOUNT)
```
`python exercises/ch03/check_suggestion.py solutions/ch03/suggested_quote_fixed.py` prints `11 passed, 0 failed`.

## 5. Reflection
- **Why the starting tests missed it.** `test_pricing.py` checks a one-day rental, a seven-day rental by a
  non-member and an unknown item. None of them combines membership with a weekly rental, so the stacked rate is
  never exercised. Passing tests prove only the cases they contain.
- **Other checks before accepting.** (1) Read and understand the code: the two `+=` lines contradict the docstring
  of the real function. (2) Human review by someone who knows the pricing rule. Automated tooling (linting, code
  scanning) is worth running as well, but it would not find this defect, because the code is valid and safe; it is
  only wrong for the business. That is why tests that encode the rule matter.

## What the exercise is meant to show
- "Looks right" and "passes the tests I happened to have" are not validation.
- A shared contract turns a business rule into a check that does not depend on who, or what, wrote the code.
- The same routine applies to any suggestion: understand it, review it, run tests that encode the rules, use tooling.
