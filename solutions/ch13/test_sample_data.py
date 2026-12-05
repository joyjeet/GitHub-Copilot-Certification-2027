import csv
import io
import random
import re
from datetime import date
from decimal import Decimal

import pytest

from report_refactored import make_report
from sample_data import EMAIL_DOMAIN, FIELDS, generate_rentals, to_csv
from trailhead.pricing import DAILY_RATES, quote

ROWS = generate_rentals(200, seed=2027)


def test_same_seed_gives_the_same_rows():
    assert generate_rentals(200, seed=2027) == ROWS
    assert generate_rentals(50, seed=2027) == ROWS[:50]


def test_a_different_seed_gives_different_rows():
    assert generate_rentals(200, seed=1) != ROWS


def test_global_random_state_is_not_touched():
    random.seed(99)
    expected = random.random()
    random.seed(99)
    generate_rentals(20, seed=5)
    assert random.random() == expected


def test_only_reserved_example_addresses():
    pattern = re.compile(r"^[a-z]+\.[a-z]+\.\d+@example\.com$")
    assert EMAIL_DOMAIN == "example.com"
    assert all(pattern.match(row["email"]) for row in ROWS)
    assert len({row["email"] for row in ROWS}) == len(ROWS)


def test_rows_follow_the_pricing_rules():
    for row in ROWS:
        priced = quote(row["item"], date.fromisoformat(row["start"]), date.fromisoformat(row["end"]), row["member"])
        assert row["days"] == priced.days
        assert Decimal(row["total"]) == priced.total
        assert Decimal(row["subtotal"]) - Decimal(row["discount"]) == Decimal(row["total"])


def test_values_are_in_range_and_cover_the_boundaries():
    assert {row["item"] for row in ROWS} == set(DAILY_RATES)
    assert all(1 <= row["days"] <= 30 for row in ROWS)
    assert {6, 7, 30} <= {row["days"] for row in ROWS}
    assert {row["member"] for row in ROWS} == {True, False}
    assert [row["rental_id"] for row in ROWS[:2]] == ["R-00001", "R-00002"]


def test_csv_round_trip():
    text = to_csv(ROWS[:5])
    parsed = list(csv.DictReader(io.StringIO(text)))
    assert text.splitlines()[0] == ",".join(FIELDS)
    assert len(parsed) == 5
    assert parsed[0]["email"] == ROWS[0]["email"]


def test_zero_rows_and_negative_count():
    assert generate_rentals(0) == []
    assert to_csv([]) == ",".join(FIELDS) + "\n"
    with pytest.raises(ValueError):
        generate_rentals(-1)


def test_rows_feed_the_report():
    text = make_report(ROWS[:3], fmt="csv")
    assert text.count("\n") == 4
    assert "oops" not in text and ",0.00\n" not in text
