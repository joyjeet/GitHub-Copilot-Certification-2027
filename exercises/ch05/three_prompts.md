# Three prompts for the same task

Type each prompt exactly, in a new chat, with `src/python/trailhead/pricing.py` open.
Responses vary from run to run. Judge them with the test, not by how confident they sound.

## Prompt 1: vague
```text
add a weekend fee
```

## Prompt 2: zero-shot and specific (an instruction, no examples)
```text
Write a Python function weekend_surcharge(item: str, start: date, end: date) -> Decimal for the Trailhead pricing rules.
Charge 25% of the item's daily rate for every charged day that is a Saturday or a Sunday.
The end date is the return date and is not charged.
Reuse DAILY_RATES, PricingError and rental_days from trailhead.pricing.
Check the item first (code UNKNOWN_ITEM), then validate the dates with rental_days.
Return a Decimal rounded half up to two decimal places. Do not use float.
```

## Prompt 3: few-shot (the same instruction plus examples)
The items and dates below are cases from `contract/pricing_cases.json`. The expected surcharges are in
`exercises/ch05/weekend_cases.json`.

```text
Write a Python function weekend_surcharge(item: str, start: date, end: date) -> Decimal for the Trailhead pricing rules.
Charge 25% of the item's daily rate for every charged day that is a Saturday or a Sunday.
The end date is the return date and is not charged.
Reuse DAILY_RATES, PricingError and rental_days from trailhead.pricing.
Check the item first (code UNKNOWN_ITEM), then validate the dates with rental_days.
Return a Decimal rounded half up to two decimal places. Do not use float.

Examples (2027-03-01 is a Monday):
weekend_surcharge("tent", date(2027, 3, 1), date(2027, 3, 2)) returns Decimal("0.00")
weekend_surcharge("tent", date(2027, 3, 1), date(2027, 3, 7)) returns Decimal("4.50")    # only Saturday the 6th is charged
weekend_surcharge("tent", date(2027, 3, 1), date(2027, 3, 8)) returns Decimal("9.00")    # Saturday and Sunday
weekend_surcharge("stove", date(2027, 3, 1), date(2027, 3, 8)) returns Decimal("3.13")   # 2 x 1.5625 = 3.125, rounded half up
weekend_surcharge("canoe", date(2027, 3, 1), date(2027, 3, 2)) raises PricingError with code "UNKNOWN_ITEM"
weekend_surcharge("tent", date(2027, 3, 5), date(2027, 3, 1)) raises PricingError with code "INVALID_DATES"
```

## One-shot variant (optional)
Keep prompt 2 and add only the stove example. One example is one-shot prompting; several examples are few-shot.
