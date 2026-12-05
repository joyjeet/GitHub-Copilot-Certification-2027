"""Chapter 2: evidence for the model risk register. Each test demonstrates one risk the register names.

These tests pass TODAY because they document current (risky) behaviour of the teaching sample. They do not
fix anything: the fix belongs to the security lab in a later chapter. Run from the repository root:
    python -m pytest -q -p no:cacheprovider solutions/ch02
"""
import sqlite3

import pytest

from trailhead.search import SEED, find_customers_unsafe, open_db


def test_r1_user_input_changes_the_meaning_of_the_query():
    """R1 insecure pattern: a crafted search term returns every customer (SQL injection)."""
    rows = find_customers_unsafe(open_db(), "zzz%' OR '1'='1' --")
    assert len(rows) == len(SEED) == 3


def test_r1_injection_can_read_a_column_the_function_does_not_select():
    """R1 impact: a UNION payload exposes the member flag, which the normal query never returns."""
    rows = find_customers_unsafe(open_db(), "zzz%' UNION SELECT id, name, member FROM customers --")
    assert sorted(row[2] for row in rows) == [0, 1, 1]


def test_r2_a_real_name_with_an_apostrophe_cannot_be_searched():
    """R2 reliability and fairness: searching for the seeded customer Casey O'Neil by surname raises an error."""
    with pytest.raises(sqlite3.OperationalError):
        find_customers_unsafe(open_db(), "O'Neil")


def test_r3_sample_data_has_only_ascii_names():
    """R3 unrepresentative sample data: no seeded name has a non-ASCII letter, so that path is never exercised."""
    assert all(name.isascii() for _, name, _, _ in SEED)


def test_r3_non_ascii_names_are_matched_case_sensitively():
    """R3 consequence: SQLite's default LIKE folds case for ASCII letters only, so some customers are harder to find."""
    conn = open_db()
    conn.execute("INSERT INTO customers VALUES (4, 'Élodie Brûlé', 'elodie@example.com', 0)")
    assert [row[1] for row in find_customers_unsafe(conn, "avery")] == ["Avery Stone"]      # ASCII: case-insensitive
    assert find_customers_unsafe(conn, "élodie") == []                                        # non-ASCII: not found
    assert [row[1] for row in find_customers_unsafe(conn, "Élodie")] == ["Élodie Brûlé"]


def test_r4_the_only_functional_search_check_is_one_happy_path():
    """R4 over-reliance: one ordinary surname works, which is all the 'reviewed' change checked."""
    assert [row[1] for row in find_customers_unsafe(open_db(), "Rivers")] == ["Blake Rivers"]
