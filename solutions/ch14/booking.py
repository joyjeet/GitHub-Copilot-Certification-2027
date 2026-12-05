"""A small booking step that joins the two modules: reserve stock, then price the rental.

Chapter 14 uses it for the integration-test lab. Each module has unit tests of its own; the
interesting questions appear only when they work together:

* Do both modules count the same days? (Both leave out the return date.)
* What happens to the reserved stock when pricing rejects the rental afterwards?
* Which error does the caller see when both modules would reject the request?
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from trailhead.inventory import Inventory
from trailhead.pricing import PricingError, Quote, quote


@dataclass(frozen=True)
class Booking:
    """A confirmed rental: the reserved days and the price."""
    item: str
    days: list[date]
    quote: Quote


def book(inventory: Inventory, item: str, start: date, end: date, member: bool = False) -> Booking:
    """Reserve one unit of ``item`` and price the rental.

    The stock is reserved first, so two customers cannot be quoted for the same last unit.
    If pricing then rejects the rental, the reservation is released before the error is
    passed on, so a failed booking never keeps stock.

    Raises:
        ValueError: If ``end`` is not after ``start`` (from the inventory).
        trailhead.inventory.OutOfStock: If the item is not free on every day. An item the shop
            does not stock has no free units, so it is reported as out of stock.
        trailhead.pricing.PricingError: If the pricing rules reject the rental, for example
            ``TOO_LONG``. Nothing stays reserved.
    """
    days = inventory.reserve(item, start, end)
    try:
        priced = quote(item, start, end, member)
    except PricingError:
        inventory.release(item, days)
        raise
    return Booking(item=item, days=days, quote=priced)
