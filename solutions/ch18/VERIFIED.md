# Chapter 18 (capstone) reference solution: what was verified, and how

Recorded 2026-12-04 on macOS with Python 3.15.2, pytest 9.2.0 and .NET SDK 10.0.107, from the `course_repo/` folder.

The reference solution was written by hand for the course. It is not GitHub Copilot output.

## Python reference (`solutions/ch18/late_returns.py`)
Command:
```bash
python -m pytest -q solutions/ch18
```
Output (last lines):
```text
........................                                                 [100%]
24 passed in 0.04s
```
The 24 checks: 15 contract cases, 6 error cases, one money-format check, one immutability check and one data check
that compares `capstone/late_return_cases.json` with the existing `quote` and `late_fee`.

## C# reference (`solutions/ch18/dotnet/`)
Command:
```bash
dotnet test solutions/ch18/dotnet
```
Output (last lines):
```text
Starting test execution, please wait...
A total of 1 test files matched the specified pattern.

Passed!  - Failed:     0, Passed:    22, Skipped:     0, Total:    22, Duration: 50 ms - Trailhead.Solutions.Ch18.dll (net10.0)
```
The 22 checks: 15 contract cases, 6 error cases and one check that the constants match the `rules` block of the JSON
file. The project references `src/dotnet/Trailhead.Rentals` and copies `capstone/late_return_cases.json` to its
output folder.

## Before the learner writes any code (expected to fail)
Command:
```bash
python -m pytest -q solutions/ch18 --impl exercises/ch18
```
Output (last lines):
```text
ERROR solutions/ch18/test_late_returns.py::test_money_is_decimal_with_two_places
ERROR solutions/ch18/test_late_returns.py::test_result_is_immutable - Failed:...
1 passed, 23 errors in 0.10s
```
The folder has no `late_returns.py`, so 23 checks stop with "does not exist". The one passing check is the data check.

## The `--impl` option and a deliberately wrong variant
Both runs used copies outside the repository (a scratch folder), so nothing was added to `src/`.
- A copy of the reference file in another folder, loaded with `--impl <folder>`: `24 passed in 0.14s`.
- The same copy changed to round each late day separately (`late_fee(item, 1) * chargeable_days`):
  `2 failed, 22 passed in 0.14s`. The failing cases were "three days late: round once, not per day" and
  "weekly discount does not reduce the fee". This shows that the cases detect the per-day rounding mistake.

## The sample application still passes
Command (from `src/python`): `python -m pytest -q`. Last line: `23 passed in 0.03s`.
The capstone files do not change `src/` or `contract/pricing_cases.json`.

## Not verified here
- No capstone milestone that uses GitHub Copilot (plan, agent mode, test generation, security review, pull request
  summary, Copilot code review) was run in this environment: no product session was available. What Copilot
  produces for the prompts is unknown until the episode is recorded, and it varies from run to run.
- The learner path `--impl src/python/trailhead` was not run against a file inside `src/`, because the course
  skeleton must not contain the answer. The same loader was checked with a scratch folder (above).
- A learner's C# test class inside `src/dotnet/Trailhead.Rentals.Tests` was not written or run. The reference C#
  tests live in their own project under `solutions/ch18/dotnet/`.
- Windows and Linux runs were not made. The commands use no platform-specific feature.
