"""Unit tests for src.pipeline.load — logic that doesn't need a real
database (e.g. SQL statement construction). Real-database behavior is
covered by tests/integration/, not here.
"""

from src.pipeline.load import _build_upsert_sql


def test_builds_expected_insert_statement():
    sql = _build_upsert_sql(["booking_id", "amount", "run_id"])

    assert "insert into raw.bookings (booking_id, amount, run_id)" in sql
    assert "values (:booking_id, :amount, :run_id)" in sql
    assert "on conflict (booking_id) do update set" in sql
    assert "amount = EXCLUDED.amount" in sql
    assert "run_id = EXCLUDED.run_id" in sql
    # the natural key itself is never reassigned in the UPDATE clause
    assert "booking_id = EXCLUDED.booking_id" not in sql
