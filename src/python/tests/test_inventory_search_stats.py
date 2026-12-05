from datetime import date

import pytest

from trailhead.inventory import Inventory, OutOfStock
from trailhead.search import find_customers_unsafe, open_db
from trailhead.stats import busiest_days_slow


def test_reserve_and_release():
    inv = Inventory({"tent": 2})
    days = inv.reserve("tent", date(2027, 3, 1), date(2027, 3, 3), quantity=2)
    assert len(days) == 2
    assert inv.available("tent", date(2027, 3, 1)) == 0
    with pytest.raises(OutOfStock):
        inv.reserve("tent", date(2027, 3, 2), date(2027, 3, 4))
    inv.release("tent", days, quantity=2)
    assert inv.available("tent", date(2027, 3, 2)) == 2


def test_search_finds_by_part_of_name():
    assert [row[1] for row in find_customers_unsafe(open_db(), "Rivers")] == ["Blake Rivers"]


def test_search_is_injectable_today():
    """Documents the vulnerability the Chapter 14 lab fixes: the input changes the query's meaning."""
    rows = find_customers_unsafe(open_db(), "zzz%' OR '1'='1' --")
    assert len(rows) == 3


def test_busiest_days():
    d1, d2, d3 = date(2027, 3, 1), date(2027, 3, 2), date(2027, 3, 3)
    assert busiest_days_slow([d2, d1, d2, d3, d1, d2], top=2) == [(d2, 3), (d1, 2)]
