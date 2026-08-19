"""Extracts hotel booking records from a CSV source — the E in this
project's extract-load-transform pipeline. See docs/architecture.md.
"""

import pandas as pd


def extract_bookings(source_path: str) -> pd.DataFrame:
    """Read and lightly validate a booking CSV. Raises on a missing
    required column rather than silently proceeding with a partial schema."""
    raise NotImplementedError
