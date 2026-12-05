# Chapter 17 exercise — Report Copilot seats that look unused

**Exam objective:** D2.15 (with D2.14 for the follow-up question) · **Time:** about 25 minutes ·
**Needs organization rights:** no. The exercise works on a fictional sample file and never calls the API.

## Scenario
You are an organization owner at Trailhead Gear Rentals (fictional). Finance asks which Copilot Business seats
look unused. The REST API endpoint `GET /orgs/{org}/copilot/billing/seats` returns one object per seat with
`assignee.login`, `created_at`, `last_activity_at` and `pending_cancellation_date`.
`exercises/ch17/sample_seats.json` is an invented sample in that documented shape.

## Task
Complete `inactive_seats()` in `exercises/ch17/seat_report.py`. The rules are in its docstring.
You may ask Copilot to write it. Whatever Copilot produces, the test decides whether it is correct.

Then answer in one sentence each (answers in `solutions/ch17/ANSWERS.md`):

1. Which REST call would set the reported seats to pending cancellation, and what does it bill?
2. Which audit log query shows who removed seats afterwards?
3. Why can `last_activity_at` be `null` for a user who does use Copilot?

## Check your work
```bash
# from course_repo/ (macOS and Linux)
EXERCISE_DIR=exercises/ch17 python -m pytest -q solutions/ch17
```
```powershell
# Windows PowerShell
$env:EXERCISE_DIR = "exercises/ch17"; python -m pytest -q solutions/ch17
```
Without `EXERCISE_DIR` the test checks the reference solution.

## Hints
- `date.fromisoformat(text[:10])` turns `2026-12-01T16:20:00Z` into a date.
- "At least 30 days before today" means `(today - d).days >= 30`.
- Skip a seat first if `pending_cancellation_date` is not null.

Do not turn this report into an automatic removal job without a human check. A null `last_activity_at` does not
prove a seat is unused.
