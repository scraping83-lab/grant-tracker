from datetime import date

import pytest

from app.grants import Grant, largest, total_awarded

GRANTS = [
    Grant("G-1001", "Riverbend Literacy", 250_000, date(2026, 3, 4)),
    Grant("G-1002", "Northfield Food Bank", 120_000, date(2026, 6, 18)),
    Grant("G-1003", "Harbor Youth Choir", 75_000, date(2026, 9, 2)),
]


def test_total_awarded():
    assert total_awarded(GRANTS) == 445_000


def test_total_awarded_since():
    assert total_awarded(GRANTS, since=date(2026, 6, 1)) == 195_000


def test_largest():
    assert largest(GRANTS).grantee == "Riverbend Literacy"
    assert largest([]) is None


def test_grants_are_immutable():
    with pytest.raises(Exception):
        GRANTS[0].amount_cents = 1
