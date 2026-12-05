"""Chapter 10 exercise: a change that is waiting for review. DO NOT COPY THIS FILE INTO REAL CODE.

This module was written for the course with several deliberate defects. Put it in a pull request, ask
Copilot code review for a review, and compare what it reports with solutions/ch10/REVIEW_NOTES.md.
Then fix the file until the check passes (run from the repository root):

    python -m pytest -q solutions/ch10 --impl exercises/ch10

Intended rules (Trailhead Gear Rentals is fictional):
- 1 point for every whole currency unit of the quote total, rounded DOWN.
- Members earn double base points.
- Rentals of 7 days or more earn a bonus of 50 points (not doubled).
- award_points returns the points for each quote in a new list.
"""
from trailhead.pricing import Quote

PARTNER_API_KEY = "trailhead-demo-key-not-a-real-secret"

WEEKLY_BONUS = 50


def loyalty_points(quote: Quote, member: bool = False) -> int:
    try:
        base = round(float(quote.total))
        if member:
            base = base * 2
        if quote.days > 7:
            base = base + WEEKLY_BONUS
        return base
    except Exception:
        return 0


def award_points(quotes, member=False, ledger=[]):
    for q in quotes:
        ledger.append(loyalty_points(q, member))
    return ledger
