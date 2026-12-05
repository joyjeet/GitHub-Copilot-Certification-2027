"""Stock reservations for Trailhead Gear Rentals (fictional company, synthetic data).

Reference solution for the Chapter 13 documentation lab. The code is the same as
``src/python/trailhead/inventory.py``; only docstrings and comments were added, and
``test_inventory_documented.py`` checks that the behaviour did not change.

A rental occupies stock on every day from the start date up to, but not including, the
return date. That is the same rule ``trailhead.pricing.rental_days`` uses for charging.

Example:
    >>> from datetime import date
    >>> inv = Inventory({"tent": 2})
    >>> inv.reserve("tent", date(2027, 3, 1), date(2027, 3, 3))
    [datetime.date(2027, 3, 1), datetime.date(2027, 3, 2)]
    >>> inv.available("tent", date(2027, 3, 1))
    1
"""
from __future__ import annotations

from datetime import date, timedelta


class OutOfStock(Exception):
    """Raised by :meth:`Inventory.reserve` when a day in the requested range has too little free stock.

    The message names the item and the first day that failed, for example
    ``tent is not available on 2027-03-02``.
    """


class Inventory:
    """In-memory stock levels and per-day reservations.

    The inventory knows how many units of each item the shop owns and how many of them
    are reserved on each calendar day. It does not know about customers or prices.

    Nothing is saved to disk and the class is not safe for use from several threads.
    """

    def __init__(self, stock: dict[str, int]):
        """Create an inventory.

        Args:
            stock: Units owned per item name, for example ``{"tent": 2, "kayak": 1}``.
                The dictionary is copied, so later changes by the caller have no effect.

        Raises:
            ValueError: If any count is negative.
        """
        for item, count in stock.items():
            if count < 0:
                raise ValueError(f"negative stock for {item}")
        self._stock = dict(stock)
        # (item, day) -> units reserved on that day. A missing key means nothing is reserved.
        self._reserved: dict[tuple[str, date], int] = {}

    def available(self, item: str, day: date) -> int:
        """Return how many units of ``item`` are free on ``day``.

        Args:
            item: Item name.
            day: The calendar day to check.

        Returns:
            Owned units minus units reserved on that day. An item the shop does not
            stock returns ``0``; it does not raise.
        """
        if item not in self._stock:
            return 0
        return self._stock[item] - self._reserved.get((item, day), 0)

    def reserve(self, item: str, start: date, end: date, quantity: int = 1) -> list[date]:
        """Reserve ``quantity`` units of ``item`` from ``start`` up to, but not including, ``end``.

        The reservation is all or nothing: every day is checked before any day is
        changed, so a failure leaves the inventory exactly as it was.

        Args:
            item: Item name.
            start: First reserved day.
            end: Return date. It is not reserved, so another rental may start on it.
            quantity: Units to reserve. Defaults to 1.

        Returns:
            The reserved days in order. Keep the list: :meth:`release` needs it.

        Raises:
            ValueError: If ``quantity`` is less than 1, or ``end`` is not after ``start``.
            OutOfStock: If any day in the range has fewer than ``quantity`` free units.
                An unknown item has no free units, so it also raises ``OutOfStock``.
        """
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        days = [start + timedelta(days=n) for n in range((end - start).days)]
        if not days:
            raise ValueError("end must be after start")
        # First pass: check every day. Second pass: write. This keeps the operation atomic.
        for day in days:
            if self.available(item, day) < quantity:
                raise OutOfStock(f"{item} is not available on {day.isoformat()}")
        for day in days:
            self._reserved[(item, day)] = self._reserved.get((item, day), 0) + quantity
        return days

    def release(self, item: str, days: list[date], quantity: int = 1) -> None:
        """Give back ``quantity`` units of ``item`` on each of ``days``.

        Args:
            item: Item name.
            days: The days to release, normally the list returned by :meth:`reserve`.
            quantity: Units to release on each day. Defaults to 1.

        Raises:
            ValueError: If a day holds fewer than ``quantity`` reserved units.

        Note:
            Unlike :meth:`reserve`, this method is not all or nothing. Days are processed
            in order, so when a later day raises, the earlier days stay released.
        """
        for day in days:
            held = self._reserved.get((item, day), 0)
            if held < quantity:
                raise ValueError(f"cannot release {quantity} {item} on {day.isoformat()}: only {held} reserved")
            if held == quantity:
                del self._reserved[(item, day)]
            else:
                self._reserved[(item, day)] = held - quantity
