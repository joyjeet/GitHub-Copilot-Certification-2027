"""Deterministic synthetic rentals for Trailhead Gear Rentals (Chapter 13 reference solution).

Everything here is invented. Customer names come from two short fixed lists, and e-mail
addresses use ``example.com``, a domain reserved for documentation, so no generated address
can belong to a real person. No real data is read.

The generator takes its own ``random.Random(seed)``, so the same seed gives the same rows on
every run, and it never touches the global random state. (Python promises a stable sequence
for ``random()``; the other methods can change between Python versions, so pin the version if
you commit generated files.) Totals are
computed by ``trailhead.pricing.quote``; they are not invented, so the rows always agree with
the pricing rules.

Run it from this folder (prints CSV)::

    PYTHONPATH=../../src/python python sample_data.py --count 5 --seed 2027
"""
from __future__ import annotations

import argparse
import csv
import io
import random
from datetime import date, timedelta

from trailhead.pricing import DAILY_RATES, MAX_RENTAL_DAYS, quote

FIRST_NAMES = ["Avery", "Blake", "Casey", "Devon", "Emery", "Finley", "Harper", "Jordan", "Kai", "Logan"]
LAST_NAMES = ["Stone", "Rivers", "Field", "Brook", "Hill", "Lake", "Wood", "Marsh"]
EMAIL_DOMAIN = "example.com"
FIELDS = ["rental_id", "customer", "email", "member", "item", "start", "end", "days", "subtotal", "discount", "total"]
SEASON_START = date(2027, 3, 1)
SEASON_DAYS = 120


def generate_rentals(count: int, seed: int = 2027) -> list[dict]:
    """Return ``count`` synthetic rental rows. The same ``count`` and ``seed`` give the same rows.

    Each row has the keys in ``FIELDS``. Money values are strings with two decimals, dates are
    ISO strings, so a row can be written to CSV or JSON without conversion. The keys
    ``customer``, ``item``, ``days`` and ``total`` are the ones the report functions read.

    Raises:
        ValueError: If ``count`` is negative.
    """
    if count < 0:
        raise ValueError("count cannot be negative")
    rng = random.Random(seed)
    items = sorted(DAILY_RATES)
    rows = []
    for number in range(1, count + 1):
        first, last = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
        member = rng.random() < 0.4
        item = rng.choice(items)
        start = SEASON_START + timedelta(days=rng.randrange(SEASON_DAYS))
        # Mostly short rentals, with the boundary lengths (6, 7, 30) included on purpose.
        days = rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 7, 10, 14, MAX_RENTAL_DAYS])
        end = start + timedelta(days=days)
        priced = quote(item, start, end, member)
        rows.append({
            "rental_id": f"R-{number:05d}",
            "customer": f"{first} {last}",
            "email": f"{first}.{last}.{number}@{EMAIL_DOMAIN}".lower(),
            "member": member,
            "item": item,
            "start": start.isoformat(),
            "end": end.isoformat(),
            "days": priced.days,
            "subtotal": str(priced.subtotal),
            "discount": str(priced.discount),
            "total": str(priced.total),
        })
    return rows


def to_csv(rows: list[dict]) -> str:
    """Return the rows as CSV text with a header line and ``\\n`` line endings."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print synthetic Trailhead rentals as CSV.")
    parser.add_argument("--count", type=int, default=10)
    parser.add_argument("--seed", type=int, default=2027)
    args = parser.parse_args(argv)
    print(to_csv(generate_rentals(args.count, args.seed)), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
