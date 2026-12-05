# Chapter 13 solutions: what was run

Recorded on 2026-12-04 on macOS 26.7.1 (Darwin x86_64) with Python 3.15.2, pytest 9.2.0 and .NET SDK 10.0.107.
The output below is copied from those runs. `python` was the interpreter of a virtual environment with pytest
installed.

These files are reference solutions written by hand. GitHub Copilot was **not** run to produce them, and no Copilot
response is recorded here: the lab steps that say "ask Copilot" need the product and a signed-in account, and their
output varies from run to run. The tests are how you check whatever Copilot gives you.

## Python

| File | What it is |
|---|---|
| `inventory_documented.py` | `src/python/trailhead/inventory.py` with docstrings and comments added, no code change |
| `report_refactored.py` | Modern version of `legacy_report.make_report` |
| `sample_data.py` | Deterministic synthetic rentals (`example.com` addresses only) |
| `test_*.py`, `conftest.py` | The proof; `conftest.py` puts `src/python` on the import path |

```
$ cd solutions/ch13
$ python -m pytest -q
...................................                                      [100%]
35 passed in 0.08s
```

Per file: `test_inventory_documented.py` 5 passed, `test_report_refactored.py` 21 passed, `test_sample_data.py`
9 passed.

What the tests show:
- `inventory_documented.py` has the same syntax tree as the original once docstrings are removed, every public name
  has a docstring, and the docstring example runs.
- `report_refactored.make_report` returns the same text as the legacy function for the pinned rows and four more
  inputs, in both formats; returns `None` for an unknown format; writes the file.
- Two calls without `totals` give the same report (`36.00` for Avery both times). The same two calls on the legacy
  function give `72.00` the second time; that contrast is also a test.
- One behaviour changed on purpose besides the shared default: an unexpected error inside `float()` is no longer
  hidden by a bare `except` (see `test_unexpected_errors_are_no_longer_swallowed`).

```
$ PYTHONPATH=../../src/python python sample_data.py --count 3 --seed 2027
rental_id,customer,email,member,item,start,end,days,subtotal,discount,total
R-00001,Blake Marsh,blake.marsh.1@example.com,True,stove,2027-06-10,2027-06-15,5,31.25,3.13,28.12
R-00002,Casey Wood,casey.wood.2@example.com,True,kayak,2027-04-05,2027-04-08,3,127.50,12.75,114.75
R-00003,Logan Rivers,logan.rivers.3@example.com,False,stove,2027-04-08,2027-04-10,2,12.50,0.00,12.50
```
These rows are from Python 3.15.2. Another Python version may give different rows for the same seed.

## C#

`dotnet/` is one xunit project. It holds `ModernInvoice.cs` and `ModernInvoiceTests.cs` and references
`src/dotnet/Trailhead.Rentals` with a relative `ProjectReference`, so the tests can call the real `LegacyInvoice`.

```
$ cd solutions/ch13/dotnet
$ dotnet test
Passed!  - Failed:     0, Passed:    17, Skipped:     0, Total:    17, Duration: 41 ms - Trailhead.Solutions.Ch13.dll (net10.0)
```

What the tests show: `ModernInvoice.PrintText()` and `PrintCsv()` equal `LegacyInvoice.Print(false)` and
`Print(true)` for the pinned invoice, for nine kinds of total text (including `oops`, empty and null), for an empty
invoice and for a long item name; output does not depend on the current culture. One difference outside the pinned
cases is recorded as a test: the text `NaN` is printed by the legacy class and counts as 0 in the modern one.

A first draft of this solution claimed that 2.675 prints as 2.67 from the legacy `double` and 2.68 from `decimal`.
The test for that claim failed: both print 2.68 on .NET 10. The claim was removed. It stays in this note as an
example of why a plausible statement about behaviour needs a test.

## The exercise starter

`exercises/ch13/my_report.py` is a copy of the legacy function. Its test file fails on purpose until the exercise
is done:

```
$ cd exercises/ch13
$ python -m pytest -q
7 failed, 6 passed in 0.05s
```
With `report_refactored.py` copied in as `my_report.py` (in a scratch folder), the same test file gave
`13 passed in 0.11s`.

## The untouched skeleton, run again afterwards

```
$ cd src/python && python -m pytest -q
23 passed in 0.03s
$ cd src/dotnet && dotnet test
Passed!  - Failed:     0, Passed:    14, Skipped:     0, Total:    14, Duration: 40 ms - Trailhead.Rentals.Tests.dll (net10.0)
```

## Not run here
- Any GitHub Copilot prompt (needs the product).
- Windows and Linux. The commands are the same; only macOS was run.
