# Chapter 6 solution: what was verified, and how

Recorded 2026-12-04 on macOS with Python 3.15.2 and pytest 9.2.0, from the `course_repo/` folder.

## Reference implementation
`solutions/ch06/deposit.py` was written by hand for the course (it is not Copilot output).

Command:
```bash
python -m pytest -q solutions/ch06
```
Output (last lines):
```text
......                                                                   [100%]
6 passed in 0.04s
```

## Starter file (expected to fail until you add the function)
Command:
```bash
python -m pytest -q solutions/ch06 --impl exercises/ch06
```
Output (last lines):
```text
ERROR solutions/ch06/test_deposit.py::test_unknown_item_raises_the_stable_error_code
6 errors in 0.05s
```

## Chapters 5 and 6 together (no --impl)
Command: `python -m pytest -q solutions/ch05 solutions/ch06` . Last line: `22 passed in 0.03s`.

## Not verified here
- Experiments 1 to 4 need GitHub Copilot in an editor. No product session was available in this environment, so
  none of the experiments was run. `MODEL_ANSWER.md` therefore describes what to look for and cites the
  documentation; it does not report observed Copilot behaviour.
- Whether the decoy file changes a particular suggestion depends on the model, the editor version and chance.
  The episode recording will show one real run.
- Run one chapter at a time when you pass `--impl`: the option is shared by the chapter test folders.
