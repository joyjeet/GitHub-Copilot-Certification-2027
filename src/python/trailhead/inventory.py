from __future__ import annotations

from datetime import date, timedelta

# NOTE FOR LEARNERS: this module has no docstrings on purpose. Chapter 13 uses it for the documentation lab.


class OutOfStock(Exception):
    pass


class Inventory:
    def __init__(self, stock: dict[str, int]):
        for item, count in stock.items():
            if count < 0:
                raise ValueError(f"negative stock for {item}")
        self._stock = dict(stock)
        self._reserved: dict[tuple[str, date], int] = {}

    def available(self, item: str, day: date) -> int:
        if item not in self._stock:
            return 0
        return self._stock[item] - self._reserved.get((item, day), 0)

    def reserve(self, item: str, start: date, end: date, quantity: int = 1) -> list[date]:
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        days = [start + timedelta(days=n) for n in range((end - start).days)]
        if not days:
            raise ValueError("end must be after start")
        for day in days:
            if self.available(item, day) < quantity:
                raise OutOfStock(f"{item} is not available on {day.isoformat()}")
        for day in days:
            self._reserved[(item, day)] = self._reserved.get((item, day), 0) + quantity
        return days

    def release(self, item: str, days: list[date], quantity: int = 1) -> None:
        for day in days:
            held = self._reserved.get((item, day), 0)
            if held < quantity:
                raise ValueError(f"cannot release {quantity} {item} on {day.isoformat()}: only {held} reserved")
            if held == quantity:
                del self._reserved[(item, day)]
            else:
                self._reserved[(item, day)] = held - quantity
