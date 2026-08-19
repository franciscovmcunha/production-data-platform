"""Structured JSON logging shared by every pipeline stage — see
docs/observability.md for what gets logged and at what level.
"""

import logging


def configure_logging(run_id: str) -> logging.Logger:
    """Return a logger that emits structured JSON (timestamp, level, module,
    message, run_id) instead of plain text — see docs/observability.md,
    "Why run_id matters"."""
    raise NotImplementedError
