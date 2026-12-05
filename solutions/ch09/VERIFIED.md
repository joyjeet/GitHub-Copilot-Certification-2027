# Chapter 9: what was verified

Checked on 2026-12-04 (macOS, GNU bash 3.2.57, Python 3.15.2, pytest 9.2.0, .NET SDK 10.0.107, ShellCheck 0.11.0),
from the `course_repo` folder. `PYTHON` pointed at the Python interpreter that has pytest installed.

## `scripts/run-tests.sh`, both suites
Command:

```
PYTHON=<path to python> bash scripts/run-tests.sh
```

Last lines of the real output (exit status 0):

```
Passed!  - Failed:     0, Passed:    14, Skipped:     0, Total:    14, Duration: 68 ms - Trailhead.Rentals.Tests.dll (net10.0)
.NET tests: PASS
```

## `scripts/run-tests.sh --python-only`
Real output (exit status 0):

```
.......................                                                  [100%]
23 passed in 0.05s
Python tests: PASS
```

## Failure path
`PYTHON=false bash scripts/run-tests.sh --python-only` printed `Python tests: FAIL` and exited with status 1.
`bash scripts/run-tests.sh --nope` printed `Unknown option: --nope` and the usage text, and exited with status 2.

## Static check
`shellcheck scripts/run-tests.sh` reported no findings.

## Contract test for the script
Command:

```
python -m pytest -q solutions/ch09 -p no:cacheprovider
```

Last lines of the real output:

```
.....                                                                    [100%]
5 passed in 0.57s
```

## Not verified here
- `scripts/run-tests.ps1` was NOT run: PowerShell is not installed on the machine used for this check. It was
  written by hand as the equivalent of the shell script and must be run on Windows before the episode is recorded.
- GitHub Copilot CLI was NOT installed or run. Every `copilot` command in the chapter is taken from the official
  documentation (read 2026-12-04) and is marked as not executed. The interactive session, the programmatic prompt,
  the resumed session and the approval prompts must be recorded by the course owner.
