"""Rental statistics in one pass: the Chapter 14 reference solution for ``trailhead/stats.py``.

``busiest_days_slow`` walks its list of already counted days for every element, and scans the
whole input again for every new day. Its work grows with (number of rentals) x (number of
distinct days), which is quadratic when most days are different. ``collections.Counter`` counts
every day in a single pass using a hash table; only the distinct days are sorted afterwards.

The result is defined by the legacy docstring, not by the implementation: most rentals first,
ties broken by the earlier date. ``test_stats_fast.py`` checks equal results on seeded random
data and prints a timing comparison. It does not assert on the timing, because timings depend
on the machine.
"""
from __future__ import annotations

from collections import Counter
from datetime import date


def busiest_days(rental_days: list[date], top: int = 3) -> list[tuple[date, int]]:
    """Return the ``top`` days with the most rentals, most rentals first, ties by earlier date."""
    counts = Counter(rental_days)
    # Counter.most_common() breaks ties by first appearance, not by date, so sort explicitly.
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return ranked[:top]
