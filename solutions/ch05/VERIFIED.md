# Chapter 5 solution: what was verified, and how

Recorded 2026-12-04 on macOS with Python 3.15.2 and pytest 9.2.0, from the `course_repo/` folder.

## Reference implementation
`solutions/ch05/weekend_pricing.py` was written by hand for the course (it is not Copilot output).

Command:
```bash
python -m pytest -q solutions/ch05
```
Output (last lines):
```text
................                                                         [100%]
16 passed in 0.03s
```

## Starter file (expected to fail until you add the function)
Command:
```bash
python -m pytest -q solutions/ch05 --impl exercises/ch05
```
Output (last lines):
```text
ERROR solutions/ch05/test_weekend_pricing.py::test_error_codes_match_quote[too long]
1 passed, 15 errors in 0.11s
```
The one passing check is the data check that needs no implementation. The 15 errors all say that
`exercises/ch05/weekend_pricing.py` has no function named `weekend_surcharge` yet.

## The sample application still passes
Command (from `src/python`): `python -m pytest -q` . Last line: `23 passed in 0.04s`.

## Not verified here
- The three prompts in `exercises/ch05/three_prompts.md` and the model prompts in `prompt_cards_improved.md` were
  **not** sent to GitHub Copilot in this environment (no product session was available). What Copilot returns for
  them is unknown until the episode is recorded, and it will vary from run to run.
- The C# prompt in card 5 uses names that exist in `src/dotnet/Trailhead.Rentals/Pricing.cs` (`PricingException`,
  `GetQuote`, `MidpointRounding.AwayFromZero`), but no C# surcharge method was written or run for this chapter.
- Run one chapter at a time when you pass `--impl`: the option is shared by the chapter test folders.
