"""Structured JSON logging shared by every pipeline stage — see
docs/observability.md for what gets logged and at what level.
"""

import json
import logging

# Attributes every stdlib LogRecord already carries — anything else on a
# record (passed in via `logger.info(..., extra={...})`) is pipeline-
# specific context (row counts, source paths, ...) and gets surfaced in the
# JSON output rather than silently dropped.
_STANDARD_RECORD_ATTRS = set(logging.LogRecord("", 0, "", 0, "", (), None).__dict__) | {
    "message",
    "asctime",
}


class _JsonFormatter(logging.Formatter):
    """Renders each LogRecord as one JSON object per line — timestamp,
    level, module, message, run_id, plus any extra context — instead of
    plain text. See docs/observability.md, "Structured logging, not print
    statements"."""

    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"),
            "level": record.levelname,
            "module": record.module,
            "message": record.getMessage(),
            "run_id": getattr(record, "run_id", None),
        }
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)
        for key, value in record.__dict__.items():
            if key not in _STANDARD_RECORD_ATTRS and key != "run_id":
                payload[key] = value
        return json.dumps(payload, default=str)


class _RunIdFilter(logging.Filter):
    """Stamps every record passing through this logger with the run_id
    given to configure_logging — see docs/observability.md, "Why run_id
    matters"."""

    def __init__(self, run_id: str):
        super().__init__()
        self.run_id = run_id

    def filter(self, record: logging.LogRecord) -> bool:
        record.run_id = self.run_id
        return True


def configure_logging(run_id: str, level: int = logging.INFO) -> logging.Logger:
    """Return a logger that emits structured JSON (timestamp, level, module,
    message, run_id) instead of plain text — see docs/observability.md,
    "Why run_id matters"."""
    logger = logging.getLogger("production_pipeline")
    logger.setLevel(level)
    logger.propagate = False

    # Re-running main() within the same process (e.g. across tests) must not
    # pile up duplicate handlers, each printing the same line again.
    logger.handlers.clear()
    logger.filters.clear()

    handler = logging.StreamHandler()
    handler.setFormatter(_JsonFormatter())
    logger.addHandler(handler)
    logger.addFilter(_RunIdFilter(run_id))

    return logger
