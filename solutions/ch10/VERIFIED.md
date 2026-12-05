# Chapter 10: what was verified

Checked on 2026-12-04 (macOS, Python 3.15.2, pytest 9.2.0), from the `course_repo` folder.

## Reference fix
Command:

```
python -m pytest -q solutions/ch10 -p no:cacheprovider
```

Last lines of the real output:

```
.......                                                                  [100%]
7 passed in 0.03s
```

## Starter with the planted defects
Command:

```
python -m pytest -q solutions/ch10 --impl exercises/ch10 -p no:cacheprovider
```

Last line of the real output:

```
6 failed, 1 passed in 0.06s
```

The one passing test is `test_members_earn_double_base_points`: doubling is correct in the starter. The six failing
tests cover the five planted defects (defect 2 is caught by two tests).

## Not verified here
The GitHub.com steps were NOT run: opening a pull request, the Copilot **Summary** action, requesting a review
from Copilot, review comments and suggested changes all need a signed-in GitHub account with a Copilot plan that
includes code review. No Copilot review comment in the chapter is quoted as fact. Whether a Copilot review reports
each planted defect is unknown until the course owner records the session, and it can differ from run to run.
