# Chapter 2: what was verified

Run on 2026-12-04, macOS (Darwin x86_64), Python 3.15.2, pytest 9.2.0, from the repository root.

## Evidence tests for the model risk register
Command:
```
python -m pytest -q -p no:cacheprovider solutions/ch02
```
Last lines of the real output:
```
......                                                                   [100%]
6 passed in 0.05s
```
The six tests document today's behaviour of the intentionally vulnerable `src/python/trailhead/search.py`:
injection returns all three customers (R1), a UNION term reads the member flag (R1), searching `O'Neil` raises
`sqlite3.OperationalError` (R2), the seed names are ASCII-only (R3), a lower-case search finds `Avery Stone` but not
`Élodie Brûlé` (R3, with a row added inside the test's in-memory database only), and one ordinary surname works (R4).

## Lab step 2
```
cd src/python && python -m pytest -q -p no:cacheprovider tests/test_inventory_search_stats.py
....                                                                     [100%]
4 passed in 0.01s
```

## Not verified here
- Lab step 4 (asking GitHub Copilot Chat to review the function) needs the product and was not run for this
  package. Responses vary; the lab text describes what to look for and quotes no response.
- `RISK_REGISTER.md` is a written model answer. Its likelihood and impact ratings are the author's judgement for a
  fictional scenario, not measurements.
