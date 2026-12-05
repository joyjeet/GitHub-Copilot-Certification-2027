"""Rental statistics (synthetic data). `busiest_days_slow` is deliberately quadratic: Chapter 14 uses it for the
performance lab. The faster version is in solutions/ch14/stats_fast.py."""
from __future__ import annotations

from datetime import date


def busiest_days_slow(rental_days: list[date], top: int = 3) -> list[tuple[date, int]]:
    """Return the `top` days with the most rentals, most rentals first, ties by earlier date."""
    counted: list[tuple[date, int]] = []
    for day in rental_days:
        already = False
        for seen, _ in counted:
            if seen == day:
                already = True
        if not already:
            n = 0
            for other in rental_days:
                if other == day:
                    n += 1
            counted.append((day, n))
    counted.sort(key=lambda pair: (-pair[1], pair[0]))
    return counted[:top]
