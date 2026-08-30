"""Extracts hotel booking records from a CSV source — the E in this
project's extract-load-transform pipeline. See docs/architecture.md.
"""

import pandas as pd

# The minimum a bookings CSV must have for the rest of the pipeline to make
# sense — booking_date and amount are exactly what fct_bookings_summary
# aggregates, and booking_id is stg_bookings' primary key. Every other
# column (guest_name, checkin_date, ...) is nice-to-have context, not
# required for the pipeline's actual job.
REQUIRED_COLUMNS = ("booking_id", "booking_date", "amount")

_DATE_COLUMNS = ("booking_date", "checkin_date", "checkout_date")


def extract_bookings(source_path: str) -> pd.DataFrame:
    """Read and lightly validate a booking CSV. Raises on a missing
    required column rather than silently proceeding with a partial schema."""
    df = pd.read_csv(source_path)

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(
            f"bookings CSV at '{source_path}' is missing required column(s): "
            f"{', '.join(missing)}"
        )

    for column in _DATE_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_datetime(df[column], errors="coerce").dt.date

    df["amount"] = pd.to_numeric(df["amount"], errors="raise")

    return df
