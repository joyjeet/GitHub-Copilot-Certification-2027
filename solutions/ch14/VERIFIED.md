# Chapter 14 solutions: what was run

Recorded on 2026-12-04 on macOS 26.7.1 (Darwin x86_64) with Python 3.15.2, pytest 9.2.0 and .NET SDK 10.0.107.
The output below is copied from those runs. `python` was the interpreter of a virtual environment with pytest
installed.

These files are reference solutions written by hand. GitHub Copilot was **not** run to produce them, and no Copilot
response is recorded here: the lab steps that say "ask Copilot" need the product and a signed-in account, and their
output varies from run to run.

## Python

| File | What it is |
|---|---|
| `test_pricing_complete.py` | The pricing cases `src/python/tests/test_pricing.py` leaves out |
| `booking.py`, `test_booking_integration.py` | A small reserve-then-quote step and its integration tests |
| `search_safe.py`, `test_search_safe.py` | Parameterized query with LIKE wildcards escaped, and the proof |
| `stats_fast.py`, `test_stats_fast.py` | `collections.Counter` version of `busiest_days_slow`, and the proof |
| `conftest.py` | Puts `src/python` on the import path |

```
$ cd solutions/ch14
$ python -m pytest -q
........................................................................ [ 72%]
........................................................                 [100%]
200 passed in 2.08s
```

Per file: `test_pricing_complete.py` 43 passed, `test_booking_integration.py` 13 passed, `test_search_safe.py`
20 passed, `test_stats_fast.py` 124 passed.

What the tests show:
- **Pricing.** 6 days has no weekly discount and 7 days has it; 30 days is allowed and 31 days raises `TOO_LONG`;
  a member renting 10 days gets 15%, not 25%; 0.625 rounds to 0.63; every error code (`UNKNOWN_ITEM`,
  `INVALID_DATES`, `TOO_LONG`, `INVALID_DAYS`) is raised by at least one test; seven late-fee cases. Four of the
  hand-written expectations are compared with `contract/pricing_cases.json`.
- **Integration.** Inventory and pricing count the same days; an out-of-stock booking reserves nothing; a booking
  that pricing rejects (31 days) releases its stock. Two findings that unit tests of the single modules cannot show:
  the inventory accepts a 31-day reservation, and an unknown item is reported as `OutOfStock` by a booking but as
  `UNKNOWN_ITEM` by pricing alone.
- **Security.** The string `zzz%' OR '1'='1' --` returns 3 rows from `find_customers_unsafe` and 0 rows from
  `find_customers`. Four more injection attempts return 0 rows and the table still has 3 rows. `Rivers` still finds
  Blake Rivers. `O'Neil` raises `sqlite3.OperationalError` in the legacy function and works in the fixed one. `%`
  and `_` are treated as text.
- **Performance.** `busiest_days` equals `busiest_days_slow` for 120 seeded random inputs, each with five values of
  `top` and the default. Timing is printed, never asserted:

```
$ python -m pytest -q -s test_stats_fast.py
...........................................................................................................................
n=  500  slow      5.25 ms   fast   0.143 ms
n= 1000  slow     21.75 ms   fast   0.310 ms
n= 2000  slow     90.55 ms   fast   0.679 ms
n= 4000  slow    355.12 ms   fast   1.557 ms
.
124 passed in 1.95s
```
These are single measurements on one machine, not a benchmark. Your numbers will differ. The shape is the point:
when the input doubles, the slow time grows about four times and the fast time about two times.

## C#

`dotnet/` is one xunit project (`PricingBoundaryTests.cs`, `LateFeeTests.cs`) that references
`src/dotnet/Trailhead.Rentals` with a relative `ProjectReference`. It uses the same expected values as the Python
tests.

```
$ cd solutions/ch14/dotnet
$ dotnet test
Passed!  - Failed:     0, Passed:    30, Skipped:     0, Total:    30, Duration: 44 ms - Trailhead.Solutions.Ch14.dll (net10.0)
```

There is no C# version of the search and statistics solutions, because the skeleton has no C# version of
`search.py` or `stats.py`.

## The exercise starter

`exercises/ch14/my_search.py` has the injection flaw on purpose. Its test file fails until the fix is in:

```
$ cd exercises/ch14
$ python -m pytest -q
7 failed, 4 passed in 0.05s
```
With `search_safe.py` copied in as `my_search.py` (in a scratch folder), the same test file gave
`11 passed in 0.03s`.

## The untouched skeleton, run again afterwards

```
$ cd src/python && python -m pytest -q
23 passed in 0.03s
$ cd src/dotnet && dotnet test
Passed!  - Failed:     0, Passed:    14, Skipped:     0, Total:    14, Duration: 40 ms - Trailhead.Rentals.Tests.dll (net10.0)
```
`test_search_is_injectable_today` in the skeleton still passes: the vulnerable function was left as it is, on
purpose, and the fix lives here.

## Not run here
- Any GitHub Copilot prompt (needs the product).
- A code scanning run. The chapter recommends code scanning as the wider check; none was run on this code.
- Windows and Linux. The commands are the same; only macOS was run.
