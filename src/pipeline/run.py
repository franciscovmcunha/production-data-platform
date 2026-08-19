"""Single entry point: extract → load, wrapped in structured logging.
dbt runs as a separate, subsequent step — see docs/architecture.md.
"""

import uuid

from src.logging_config import configure_logging
from src.pipeline.extract import extract_bookings
from src.pipeline.load import load_bookings


def main(source_path: str, connection_string: str) -> None:
    run_id = str(uuid.uuid4())
    logger = configure_logging(run_id)
    raise NotImplementedError


if __name__ == "__main__":
    main(source_path="data/raw/hotels/alecrim_ao_chiado/bookings.csv", connection_string="")
