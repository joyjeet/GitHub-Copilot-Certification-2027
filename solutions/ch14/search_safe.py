"""Customer search without SQL injection: the Chapter 14 reference fix for ``trailhead/search.py``.

Two separate problems are fixed, and it helps to keep them apart:

1. **SQL injection.** The legacy function builds the SQL text from user input, so input can change
   what the statement does. Here the SQL text is a constant and the input travels as a bound
   parameter (the ``?`` placeholder). The database never parses it as SQL.
2. **LIKE wildcards.** Binding does not stop ``%`` and ``_`` from acting as wildcards inside a LIKE
   pattern. That is not injection, but a search for ``%`` would match every customer. The input is
   escaped and the statement declares the escape character with ``ESCAPE``.

A parameterized query protects this statement only. It is not a review of the whole application.
"""
from __future__ import annotations

import sqlite3

ESCAPE = "\\"
QUERY = "SELECT id, name, email FROM customers WHERE name LIKE ? ESCAPE '\\' ORDER BY id"


def escape_like(text: str) -> str:
    """Return ``text`` with the LIKE wildcards ``%`` and ``_`` (and the escape character) made literal."""
    return (
        text.replace(ESCAPE, ESCAPE + ESCAPE)     # the escape character first, or it would be doubled twice
        .replace("%", ESCAPE + "%")
        .replace("_", ESCAPE + "_")
    )


def find_customers(conn: sqlite3.Connection, name: str) -> list[tuple]:
    """Return ``(id, name, email)`` for customers whose name contains ``name``, ordered by id.

    The match is a plain "contains" search. As in the legacy function, SQLite's LIKE ignores case
    for ASCII letters, and an empty ``name`` matches every customer.
    """
    pattern = f"%{escape_like(name)}%"
    return conn.execute(QUERY, (pattern,)).fetchall()
