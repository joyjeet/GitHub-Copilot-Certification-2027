"""Chapter 17 reference solution: find Copilot seats that look unused.

Input: the parsed JSON of GET /orgs/{org}/copilot/billing/seats
(https://docs.github.com/en/rest/copilot/copilot-user-management). This module never calls the API.
"""
from __future__ import annotations

from datetime import date


def _day(timestamp: str) -> date:
    return date.fromisoformat(timestamp[:10])


def inactive_seats(response: dict, today: date, days: int = 30) -> list[str]:
    """Return the logins of seats that look unused, sorted alphabetically.

    A seat looks unused when ALL of these are true:
    - it is not already pending cancellation (pending_cancellation_date is null);
    - the seat was created at least `days` days before `today` (give new users time);
    - last_activity_at is null, or is at least `days` days before `today`.
    Compare calendar dates in UTC (the first 10 characters of the timestamps).
    """
    logins = []
    for seat in response.get("seats", []):
        if seat.get("pending_cancellation_date"):
            continue
        if (today - _day(seat["created_at"])).days < days:
            continue
        last = seat.get("last_activity_at")
        if last is None or (today - _day(last)).days >= days:
            logins.append(seat["assignee"]["login"])
    return sorted(logins)
