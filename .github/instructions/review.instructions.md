---
applyTo: "**"
excludeAgent: "cloud-agent"
---
# Review standards for Trailhead Gear Rentals

These standards are for Copilot code review. Comment only when a rule below is broken or a defect is likely.

## Correctness
- Flag money held in `float` or `double`, and rounding that is not half away from zero.
- Flag a pricing rule changed in only one language. Python and C# must stay in step.
- Flag changes to `contract/pricing_cases.json` that arrive without a matching change to the pricing rules.
- Flag a renamed or removed error code (`UNKNOWN_ITEM`, `INVALID_DATES`, `TOO_LONG`, `INVALID_DAYS`).

## Security and privacy
- Flag SQL built by joining or formatting strings. Ask for a parameterized query.
- Flag credentials, access tokens or real personal data in code, tests or sample data.

## Tests
- Flag a behaviour change that arrives without a test.
- Flag a deleted or weakened assertion, and ask for the reason.

## Out of scope
- Do not comment on formatting that a formatter would fix.
- Do not ask for new dependencies.
