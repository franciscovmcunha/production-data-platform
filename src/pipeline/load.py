"""Loads extracted booking records into PostgreSQL — the L in this
project's extract-load-transform pipeline.
"""

from typing import Iterable, Optional

import pandas as pd
from sqlalchemy import create_engine, text

CREATE_SCHEMA_AND_TABLE_SQL = """
create schema if not exists raw;

create table if not exists raw.bookings (
    booking_id text primary key,
    guest_name text,
    booking_date date,
    checkin_date date,
    checkout_date date,
    nights integer,
    amount numeric(10, 2),
    currency text,
    run_id text,
    loaded_at timestamptz not null default now()
);
"""


def _build_upsert_sql(columns: Iterable[str]) -> str:
    """Build the INSERT ... ON CONFLICT (booking_id) DO UPDATE statement
    used to load a batch of rows into raw.bookings, given the row dict's
    column names. Pure string building — no I/O — so this is unit-testable
    without a database; see tests/unit/test_load.py.

    Upserting on booking_id (the natural key) rather than appending is what
    makes load_bookings idempotent — re-loading the same extract updates
    the same rows in place instead of duplicating them."""
    columns = list(columns)
    column_list = ", ".join(columns)
    placeholders = ", ".join(f":{column}" for column in columns)
    update_columns = [column for column in columns if column != "booking_id"]
    update_clause = ", ".join(f"{column} = EXCLUDED.{column}" for column in update_columns)

    return (
        f"insert into raw.bookings ({column_list}) values ({placeholders}) "
        f"on conflict (booking_id) do update set {update_clause}"
    )


def load_bookings(
    df: pd.DataFrame, connection_string: str, run_id: Optional[str] = None
) -> int:
    """Load `df` into the raw.bookings table. Returns the number of rows
    written. Idempotent per run_id — re-running the same extract does not
    duplicate rows."""
    df = df.copy()
    if run_id is not None:
        df["run_id"] = run_id

    engine = create_engine(connection_string)
    upsert_sql = _build_upsert_sql(df.columns)
    rows = df.to_dict(orient="records")

    with engine.begin() as connection:
        connection.execute(text(CREATE_SCHEMA_AND_TABLE_SQL))
        if rows:
            connection.execute(text(upsert_sql), rows)

    return len(rows)
