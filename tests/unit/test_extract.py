"""Unit tests for src.pipeline.extract — pure function tests, no database,
no Docker required. Run against a small synthetic fixture CSV.
"""

import pytest


@pytest.mark.skip(reason="extract not implemented yet")
def test_raises_on_missing_required_column():
    raise NotImplementedError


@pytest.mark.skip(reason="extract not implemented yet")
def test_returns_expected_row_count():
    raise NotImplementedError
