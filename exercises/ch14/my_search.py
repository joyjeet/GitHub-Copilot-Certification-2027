"""Chapter 14 exercise starter. `find_customers` has the same flaw as trailhead/search.py: the SQL text
is built from user input. Your task (see README.md in this folder): fix it, and prove the fix with
test_my_search.py. Never copy this version into real code.
"""
from __future__ import annotations

import sqlite3


def find_customers(conn: sqlite3.Connection, name: str) -> list[tuple]:
    query = "SELECT id, name, email FROM customers WHERE name LIKE '%" + name + "%' ORDER BY id"
    return conn.execute(query).fetchall()
