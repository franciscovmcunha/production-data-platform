"""Runs src.pipeline.run against a real, containerized PostgreSQL (started
by docker-compose in CI — see docs/testing_strategy.md, "Why integration
tests need a real Postgres, not a mock").
"""

import pytest


@pytest.mark.skip(reason="pipeline not implemented yet")
def test_extract_then_load_against_real_postgres():
    raise NotImplementedError


@pytest.mark.skip(reason="pipeline not implemented yet")
def test_rerunning_the_same_source_does_not_duplicate_rows():
    raise NotImplementedError
