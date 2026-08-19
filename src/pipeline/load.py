"""Loads extracted booking records into PostgreSQL — the L in this
project's extract-load-transform pipeline.
"""

import pandas as pd


def load_bookings(df: pd.DataFrame, connection_string: str) -> int:
    """Load `df` into the raw.bookings table. Returns the number of rows
    written. Idempotent per run_id — re-running the same extract does not
    duplicate rows."""
    raise NotImplementedError
