# Chapter 17 — what was checked, and how

Checked on 2026-12-04, macOS, Python 3.15.2, pytest 9.2.0.

## Reference solution (runs offline on the fictional sample file)
Command, from `course_repo/`:
```
python -m pytest -q -p no:cacheprovider solutions/ch17
```
Last lines of the real output:
```
.......                                                                  [100%]
7 passed in 0.02s
```

## Starter file (expected to fail until you write the function)
Command: `EXERCISE_DIR=exercises/ch17 python -m pytest -q -p no:cacheprovider solutions/ch17`
Result: 7 failed (each test stops at `NotImplementedError`), which is the intended starting state.

## `docs/admin/rest-api-seats.sh`
- `bash -n docs/admin/rest-api-seats.sh` exited 0 (syntax check, GNU bash 3.2.57).
- The two refusal checks were run without network access to any API: without `CONFIRM_ORG`, and with
  `CONFIRM_ORG` set but `GH_TOKEN` unset, the script printed its "Refusing to run" message and exited 1.
- **The script has never called the GitHub API.** No seat was listed, added or removed. The calls need an
  organization owner and change billing, so they are demonstrated by the owner in the video and cannot be
  verified here.

## Not verified here
- Real API responses. `exercises/ch17/sample_seats.json` is an invented sample in the documented shape.
- Audit log queries in `docs/admin/audit-log-queries.md`: the qualifiers and event names were read on the
  official pages, not run against an organization.
