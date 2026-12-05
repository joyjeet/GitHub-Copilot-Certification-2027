"""Chapter 4 exercise: explain, fix and test with Copilot Chat (Trailhead Gear Rentals, fictional data).

This function has defects on purpose. Do not fix it by hand first: use the chat commands from the chapter
(/explain, /fix, /tests) and the #-context variables, then let the tests decide.
"""
from decimal import Decimal

from trailhead.pricing import Quote


def summarize(quotes: list[Quote]) -> dict:
    """Summarize a list of quotes.

    Returns a dictionary with:
      count         number of quotes
      total_days    sum of charged days
      revenue       sum of the totals (after discount), as Decimal
      average_days  total_days / count rounded to 1 decimal place; 0.0 for an empty list
      longest_item  item of the quote with the most days; the first one wins a tie; None for an empty list
    """
    total_days = 0
    revenue = Decimal("0")
    longest = quotes[0]
    for q in quotes[1:]:
        total_days += q.days
        revenue += q.subtotal
        if q.days >= longest.days:
            longest = q
    return {
        "count": len(quotes),
        "total_days": total_days,
        "revenue": revenue,
        "average_days": round(total_days / len(quotes), 1),
        "longest_item": longest.item,
    }
