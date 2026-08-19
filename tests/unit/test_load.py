"""Unit tests for src.pipeline.load — logic that doesn't need a real
database (e.g. SQL statement construction). Real-database behavior is
covered by tests/integration/, not here.
"""

import pytest


@pytest.mark.skip(reason="load not implemented yet")
def test_builds_expected_insert_statement():
    raise NotImplementedError
