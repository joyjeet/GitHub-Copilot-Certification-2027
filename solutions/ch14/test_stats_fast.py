"""Prove equal results first; measure second. Run with ``-s`` to see the timing lines."""
import random
import time
from datetime import date, timedelta

import pytest

from stats_fast import busiest_days
from trailhead.stats import busiest_days_slow

FIRST = date(2027, 3, 1)


def random_days(count: int, distinct: int, seed: int) -> list[date]:
    rng = random.Random(seed)
    return [FIRST + timedelta(days=rng.randrange(distinct)) for _ in range(count)]


def test_pinned_example_from_the_existing_test():
    d1, d2, d3 = date(2027, 3, 1), date(2027, 3, 2), date(2027, 3, 3)
    assert busiest_days([d2, d1, d2, d3, d1, d2], top=2) == [(d2, 3), (d1, 2)]


@pytest.mark.parametrize("seed", range(20))
@pytest.mark.parametrize("count, distinct", [(0, 1), (1, 1), (10, 3), (200, 5), (500, 60), (800, 365)])
def test_same_result_as_the_slow_version_on_seeded_random_data(count, distinct, seed):
    days = random_days(count, distinct, seed)
    for top in (0, 1, 3, 10, distinct + 5):
        assert busiest_days(days, top) == busiest_days_slow(days, top)
    assert busiest_days(days) == busiest_days_slow(days)             # default top


def test_ties_go_to_the_earlier_date_whatever_the_input_order():
    early, late = date(2027, 3, 1), date(2027, 3, 9)
    assert busiest_days([late, early, late, early], top=1) == [(early, 2)]
    assert busiest_days([late, early, late, early], top=1) == busiest_days_slow([late, early, late, early], top=1)


def test_empty_input_and_input_is_not_modified():
    assert busiest_days([]) == []
    days = random_days(50, 7, seed=1)
    copy = list(days)
    busiest_days(days)
    assert days == copy


def test_timing_comparison_is_printed_not_asserted():
    print()
    for count in (500, 1000, 2000, 4000):
        days = random_days(count, distinct=count, seed=count)       # many distinct days: the slow case
        started = time.perf_counter()
        slow = busiest_days_slow(days, 5)
        slow_seconds = time.perf_counter() - started
        started = time.perf_counter()
        fast = busiest_days(days, 5)
        fast_seconds = time.perf_counter() - started
        assert fast == slow                                           # correctness only; no timing assertion
        print(f"n={count:5d}  slow {slow_seconds * 1000:9.2f} ms   fast {fast_seconds * 1000:7.3f} ms")
