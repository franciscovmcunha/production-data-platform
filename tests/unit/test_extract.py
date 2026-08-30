"""Unit tests for src.pipeline.extract — pure function tests, no database,
no Docker required. Run against a small synthetic fixture CSV.
"""

import pytest

from src.pipeline.extract import extract_bookings


def test_raises_on_missing_required_column(tmp_path):
    csv_path = tmp_path / "missing_amount.csv"
    csv_path.write_text("booking_id,booking_date\nBK-1,2026-01-01\n")

    with pytest.raises(ValueError, match="missing required column"):
        extract_bookings(str(csv_path))


def test_returns_expected_row_count(tmp_path):
    csv_path = tmp_path / "bookings.csv"
    csv_path.write_text(
        "booking_id,guest_name,booking_date,checkin_date,checkout_date,nights,amount,currency\n"
        "BK-1,Jane Doe,2026-01-01,2026-01-02,2026-01-04,2,150.00,EUR\n"
        "BK-2,John Roe,2026-01-02,2026-01-05,2026-01-06,1,80.00,EUR\n"
        "BK-3,Ana Silva,2026-01-03,2026-01-10,2026-01-12,2,210.50,EUR\n"
    )

    df = extract_bookings(str(csv_path))

    assert len(df) == 3
    assert list(df["booking_id"]) == ["BK-1", "BK-2", "BK-3"]
    assert df["amount"].dtype.kind == "f"
