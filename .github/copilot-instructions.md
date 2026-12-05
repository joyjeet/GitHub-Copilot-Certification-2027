# Trailhead Gear Rentals: repository instructions for GitHub Copilot

Trailhead Gear Rentals is a fictional company. This repository is a teaching sample: one small rental-pricing
library implemented twice, in Python and in C#, with the same rules.

## Layout
- `src/python/trailhead/` is the Python package. Its tests are in `src/python/tests/`.
- `src/dotnet/Trailhead.Rentals/` is the C# library. Its tests are in `src/dotnet/Trailhead.Rentals.Tests/`.
- `contract/pricing_cases.json` holds the shared pricing cases. Both implementations must satisfy them.
- `exercises/chNN/` and `solutions/chNN/` hold one exercise per course chapter.

## Build and test
- Python: run `python -m pytest -q` from `src/python`.
- C#: run `dotnet test` from `src/dotnet`.
- Run the tests for the language you changed before you report that a task is complete.

## Rules for every change
- A pricing rule changes in both languages or in neither. Say so when a request touches only one of them.
- Never edit `contract/pricing_cases.json` to make a failing test pass.
- Money is a decimal type, never binary floating point. Round to cents, half away from zero.
- Pricing errors carry a stable code: `UNKNOWN_ITEM`, `INVALID_DATES`, `TOO_LONG`, `INVALID_DAYS`. Do not rename a code.
- All customers, e-mail addresses and prices are invented. Use `example.com` for sample addresses.
- Never add real personal data, credentials or access tokens to code, tests or sample data.
- `search.py`, `stats.py`, `legacy_report.py` and `LegacyInvoice.cs` are flawed on purpose for later labs. Change them
  only when the task asks for it.
