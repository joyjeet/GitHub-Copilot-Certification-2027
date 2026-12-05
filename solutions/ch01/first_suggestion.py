"""Chapter 1 exercise: reference solution. Your accepted suggestion may look different and still pass the tests."""
from trailhead.pricing import Quote


def describe_quote(q: Quote) -> str:
    """Return one receipt line for a quote, for example: tent x 7 days: 126.00 - 18.90 = 107.10"""
    unit = "day" if q.days == 1 else "days"
    return f"{q.item} x {q.days} {unit}: {q.subtotal:.2f} - {q.discount:.2f} = {q.total:.2f}"
