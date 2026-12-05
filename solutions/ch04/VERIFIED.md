# Chapter 4 exercise: verification record

Recorded 2026-12-04 on macOS with Python 3.15.2 and pytest 9.2.0, from the `course_repo` folder.

## Reference solution
Command:
```
TRAILHEAD_TARGET=solution python -m pytest -q -p no:cacheprovider exercises/ch04
```
Last lines of the real output:
```
.....                                                                    [100%]
5 passed in 0.01s
```

## Untouched starter (expected to fail until the learner does the exercise)
Command:
```
python -m pytest -q -p no:cacheprovider exercises/ch04
```
Last line of the real output:
```
5 failed in 0.04s
```

## Not verified here
The chat steps (`/explain`, `/fix`, `/tests`, `#selection`, the feedback control) need a signed-in GitHub Copilot
session and were not run in this environment. No Copilot output is recorded in this file. The reference solution was
written by hand; a fix produced with Copilot Chat may differ and still pass.
