"""Chapter 4 exercise: reference solution. A fix produced with Copilot Chat may look different and still pass."""
from decimal import Decimal

from trailhead.pricing import Quote


def summarize(quotes: list[Quote]) -> dict:
    """Summarize a list of quotes: count, total_days, revenue (sum of totals), average_days, longest_item."""
    if not quotes:
        return {"count": 0, "total_days": 0, "revenue": Decimal("0"), "average_days": 0.0, "longest_item": None}
    total_days = 0
    revenue = Decimal("0")
    longest = quotes[0]
    for q in quotes:                    # every quote counts, including the first
        total_days += q.days
        revenue += q.total              # revenue is what the customer pays, after discount
        if q.days > longest.days:       # strictly greater: the first quote wins a tie
            longest = q
    return {
        "count": len(quotes),
        "total_days": total_days,
        "revenue": revenue,
        "average_days": round(total_days / len(quotes), 1),
        "longest_item": longest.item,
    }
