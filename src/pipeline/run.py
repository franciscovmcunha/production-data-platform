"""Single entry point: extract → load, wrapped in structured logging.
dbt runs as a separate, subsequent step — see docs/architecture.md.
"""

import os
import uuid

from src.logging_config import configure_logging
from src.pipeline.extract import extract_bookings
from src.pipeline.load import load_bookings

DEFAULT_SOURCE_PATH = "data/sample/sample_bookings.csv"


def main(source_path: str, connection_string: str) -> None:
    run_id = str(uuid.uuid4())
    logger = configure_logging(run_id)

    logger.info("pipeline started", extra={"source_path": source_path})
    try:
        bookings = extract_bookings(source_path)
        logger.info("extract complete", extra={"rows_extracted": len(bookings)})

        rows_loaded = load_bookings(bookings, connection_string, run_id=run_id)
        logger.info("load complete", extra={"rows_loaded": rows_loaded})
    except Exception:
        logger.error("pipeline failed", exc_info=True)
        raise

    logger.info("pipeline finished")


if __name__ == "__main__":
    main(
        source_path=os.environ.get("BOOKINGS_SOURCE_PATH", DEFAULT_SOURCE_PATH),
        connection_string=os.environ.get("DATABASE_URL", ""),
    )
