"""Rental report: the Chapter 13 reference refactoring of ``trailhead/legacy_report.py``.

Same text output as the legacy ``make_report`` for the pinned cases, with the old-style
constructs removed one at a time:

==============================  ===========================================================
Legacy construct                Here
==============================  ===========================================================
``totals={}`` mutable default   ``totals=None``; a new dictionary is created for each call
bare ``except:``                ``except (KeyError, TypeError, ValueError)``
``os.path`` + ``open/close``    ``pathlib.Path.mkdir`` and ``Path.write_text``
``%`` formatting, ``+`` joins   f-strings
``while i < len(...)``          ``for`` loops
one long function with a flag   one small function per job; a table maps a format to a renderer
==============================  ===========================================================

Behaviour kept on purpose, because callers and the characterization tests depend on it:

* an unknown format returns ``None`` (it does not raise);
* a missing or unreadable ``total`` counts as ``0.0``;
* amounts are ``float``, as in the legacy code, so the printed text is identical. Moving the
  amounts to ``decimal.Decimal`` would be a behaviour change and belongs in a separate step;
* a caller may still pass its own ``totals`` dictionary to accumulate over several reports.

The one deliberate behaviour change: two calls WITHOUT ``totals`` no longer share state.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from pathlib import Path
from typing import Any

Rental = Mapping[str, Any]
Totals = dict[str, float]

TXT_TITLE = "TRAILHEAD GEAR RENTALS - REPORT"
TXT_RULE_WIDTH = 31
CSV_HEADER = "customer,item,days,total"


def parse_total(rental: Rental) -> float:
    """Return the rental's total as a float, or ``0.0`` when it is missing or not a number."""
    try:
        return float(rental["total"])
    except (KeyError, TypeError, ValueError):
        return 0.0


def add_to_totals(rentals: Iterable[Rental], totals: Totals) -> Totals:
    """Add each rental's total to its customer's entry in ``totals`` and return ``totals``."""
    for rental in rentals:
        customer = rental["customer"]
        totals[customer] = totals.get(customer, 0.0) + parse_total(rental)
    return totals


def render_txt(rentals: Iterable[Rental], totals: Totals) -> list[str]:
    """Return the lines of the fixed-width text report, ending with one total line per customer."""
    lines = [TXT_TITLE, "=" * TXT_RULE_WIDTH]
    lines += [
        f"{r['customer']:<12} {r['item']:<10} {r['days']:2d} days  ${parse_total(r):8.2f}"
        for r in rentals
    ]
    lines.append("-" * TXT_RULE_WIDTH)
    lines += [f"{customer:<12} total ${totals[customer]:8.2f}" for customer in sorted(totals)]
    return lines


def render_csv(rentals: Iterable[Rental], totals: Totals) -> list[str]:
    """Return the lines of the CSV report. ``totals`` is unused; it keeps both renderers interchangeable."""
    return [CSV_HEADER] + [f"{r['customer']},{r['item']},{r['days']},{parse_total(r):.2f}" for r in rentals]


RENDERERS: dict[str, Callable[[Iterable[Rental], Totals], list[str]]] = {
    "txt": render_txt,
    "csv": render_csv,
}


def write_report(text: str, out: str | Path) -> Path:
    """Write ``text`` to ``out``, creating missing parent folders, and return the path."""
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def make_report(
    rentals: list[Rental],
    fmt: str = "txt",
    out: str | Path | None = None,
    totals: Totals | None = None,
) -> str | None:
    """Build a rental report and optionally write it to a file.

    Args:
        rentals: Rows with the keys ``customer``, ``item``, ``days`` (an int) and ``total``.
        fmt: ``"txt"`` or ``"csv"``.
        out: Optional file path. Missing parent folders are created.
        totals: Optional dictionary of running totals per customer. It is updated in place.
            When omitted, a new dictionary is used for this call only.

    Returns:
        The report text, or ``None`` when ``fmt`` is not a known format.
    """
    render = RENDERERS.get(fmt)
    if render is None:
        return None
    if totals is None:
        totals = {}
    add_to_totals(rentals, totals)
    text = "\n".join(render(rentals, totals)) + "\n"
    if out is not None:
        write_report(text, out)
    return text
