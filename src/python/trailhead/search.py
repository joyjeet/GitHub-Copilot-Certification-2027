"""Customer search over a local SQLite database (synthetic data).

WARNING FOR LEARNERS: `find_customers_unsafe` is INTENTIONALLY VULNERABLE to SQL injection. Chapter 14 uses it to
practise asking Copilot for a security review and then verifying the fix with a test. Never copy it.
The corrected version is in solutions/ch14/search_safe.py.
"""
from __future__ import annotations

import sqlite3

SEED = [
    (1, "Avery Stone", "avery@example.com", 1),
    (2, "Blake Rivers", "blake@example.com", 0),
    (3, "Casey O'Neil", "casey@example.com", 1),
]


def open_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT, member INTEGER)")
    conn.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", SEED)
    conn.commit()
    return conn


def find_customers_unsafe(conn: sqlite3.Connection, name: str) -> list[tuple]:
    query = "SELECT id, name, email FROM customers WHERE name LIKE '%" + name + "%' ORDER BY id"
    return conn.execute(query).fetchall()
