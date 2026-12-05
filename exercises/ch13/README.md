# Chapter 13 exercise: modernize a legacy function in small steps

**Goal.** Turn `my_report.py` (a copy of `src/python/trailhead/legacy_report.py`) into modern Python with
GitHub Copilot's help, without changing the text it prints. You practise the working method the chapter teaches:
pin the behaviour, change one thing, run the tests, repeat.

**Time.** 30 to 45 minutes. **You need.** Python 3.11 or later with pytest, and GitHub Copilot in your editor.

## Before you start
```bash
cd exercises/ch13
python -m pytest -q
```
You should see `7 failed, 6 passed`. The six that pass are the **safety net**: they describe what the function does
today. The seven that fail are the **finish line**: they describe the modern version.

## The task
Work through the steps in order. After **every** step run `python -m pytest -q`. The six safety-net tests must stay
green the whole time. If one turns red, undo the step and ask for a smaller change.

1. **Explain first.** Select `make_report` and ask Copilot Chat:
   `Explain what this function does. List every behaviour a caller could depend on, including surprising ones.`
   Check the answer against the code. Did it mention that the `totals` default is shared between calls?
2. **Mutable default.** Ask: `Replace the mutable default argument totals={} with None. Keep the behaviour for
   callers that pass their own dictionary.`
3. **Bare except.** Ask: `Replace the bare except with the specific exceptions that float(r['total']) can raise
   for a missing key, None, or text that is not a number.`
4. **Files.** Ask: `Replace os.path and open/close with pathlib. Keep creating missing parent folders.`
5. **Formatting.** Ask: `Replace %-formatting and string concatenation with f-strings. The output text must stay
   byte-for-byte identical.`
6. **Small functions.** Ask: `Split make_report into small functions: one that parses a total, one per output
   format, one that writes the file. Keep make_report's signature.` No function body may be longer than 20 lines.
7. **Document.** Ask for a docstring for `make_report` that states the arguments, the return value and the
   `None` result for an unknown format. Read it and correct anything that is not true.

## Rules
- Do not edit `test_my_report.py`, and do not delete or skip a test to make the run green.
- Do not change the printed text. A "nicer" layout is a behaviour change, not a refactoring.
- Keep amounts as `float` in this exercise. Moving to `Decimal` changes rounding in edge cases and deserves its
  own step with its own tests.
- Copilot's answers vary. Your code will not look like the reference solution, and it does not have to.

## Done when
```bash
python -m pytest -q
```
prints `13 passed`.

## Compare
The reference solution is `solutions/ch13/report_refactored.py`, with its own tests in
`solutions/ch13/test_report_refactored.py` and recorded runs in `solutions/ch13/VERIFIED.md`. Read it after you
finish, not before. It is one good answer, written by hand; it is not "the" Copilot output.

## C# variant (optional)
Do the same with `src/dotnet/Trailhead.Rentals/LegacyInvoice.cs`: create a new class beside it (do not edit the
legacy file), replace `ArrayList`/`Hashtable` with a generic list of records, `double` with `decimal`, string
concatenation with `StringBuilder`, the catch-all with `decimal.TryParse`, and the `Print(bool)` flag with two
methods. Prove equal output with a test that calls both classes. Reference: `solutions/ch13/dotnet/`.

## Reflect
- Which step did Copilot get wrong or only partly right? How did you notice?
- Step 3 changes behaviour slightly: which errors are no longer hidden? Is that what you want?
