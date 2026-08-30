"""Runs src.pipeline.run against a real, containerized PostgreSQL (started
by docker-compose in CI — see docs/testing_strategy.md, "Why integration
tests need a real Postgres, not a mock").
"""

import os

import pytest
from sqlalchemy import create_engine, text

from src.pipeline.extract import extract_bookings
from src.pipeline.load import load_bookings

SAMPLE_CSV = os.path.join(
    os.path.dirname(__file__), "..", "..", "data", "sample", "sample_bookings.csv"
)


@pytest.fixture
def database_url():
    url = os.environ.get("DATABASE_URL")
    if not url:
        pytest.skip("DATABASE_URL not set — integration tests need a real Postgres")
    return url


@pytest.fixture(autouse=True)
def clean_bookings_table(database_url):
    """Each test starts from an empty raw.bookings — see load.py's
    CREATE_SCHEMA_AND_TABLE_SQL for the schema this truncates."""
    engine = create_engine(database_url)
    with engine.begin() as connection:
        connection.execute(
            text("create schema if not exists raw; "
                 "drop table if exists raw.bookings cascade;")
        )
    yield


def test_extract_then_load_against_real_postgres(database_url):
    bookings = extract_bookings(SAMPLE_CSV)

    rows_loaded = load_bookings(bookings, database_url, run_id="test-run-1")

    assert rows_loaded == len(bookings)
    engine = create_engine(database_url)
    with engine.connect() as connection:
        count = connection.execute(text("select count(*) from raw.bookings")).scalar()
    assert count == len(bookings)


def test_rerunning_the_same_source_does_not_duplicate_rows(database_url):
    bookings = extract_bookings(SAMPLE_CSV)

    load_bookings(bookings, database_url, run_id="test-run-2")
    load_bookings(bookings, database_url, run_id="test-run-3")

    engine = create_engine(database_url)
    with engine.connect() as connection:
        count = connection.execute(text("select count(*) from raw.bookings")).scalar()
    assert count == len(bookings)
