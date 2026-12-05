# Chapter 12: what was verified

Run on 2026-12-04, macOS (Darwin x86_64), Python 3.15.2, pytest 9.2.0, from the repository root.

## The answer checker
```
python solutions/ch12/check_answers.py solutions/ch12/answers.json
OK  Part A order: all 7 steps in order
OK  Part A inbound steps: correct
OK  Part B S1: correct
OK  Part B S2: correct
OK  Part B S3: correct
OK  Part B S4: correct
OK  Part B S5: correct
7 of 7 checks correct
```
Exit status 0. On the untouched `exercises/ch12/answers_template.json` it ends with `0 of 7 checks correct`
(exit status 1).

## Tests of the checker
```
python -m pytest -q -p no:cacheprovider solutions/ch12
......                                                                   [100%]
6 passed in 0.10s
```

## What "verified" means for this chapter
- The **order of the seven steps** and their names were compared with the Microsoft Learn unit "GitHub Copilot user
  prompt process flow" as fetched on 2026-12-04. The tests check that the key is internally consistent; they cannot
  check that Microsoft Learn still says the same thing later.
- The **symptom mapping** is the author's reading of the official pages listed in `MODEL_ANSWER.md`. It is a
  teaching exercise, not a diagnostic tool: a real symptom can have more than one cause.

## Not verified here
- Lab steps 2 and 3 (an inline suggestion in `pricing.py`, a chat question about a function that does not exist)
  need the product and were not run for this package.
- No claim is made about the internal implementation of GitHub Copilot beyond what the cited pages state.
