"""Chapter 1 exercise: your first inline suggestion (Trailhead Gear Rentals, fictional data).

Open this file in your editor with GitHub Copilot enabled. Put the cursor on the line marked below, delete it, and
wait for a suggestion. Read the suggestion before you accept it: the tests decide whether it is right, not Copilot.
"""
from trailhead.pricing import Quote


def describe_quote(q: Quote) -> str:
    """Return one receipt line for a quote.

    Format:  <item> x <days> day(s): <subtotal> - <discount> = <total>
    Use the word "day" when days is 1 and "days" otherwise. Amounts keep two decimal places.

    Example: tent x 7 days: 126.00 - 18.90 = 107.10
    """
    raise NotImplementedError("Delete this line and let Copilot suggest the body.")
