# Observability

## Structured logging, not print statements

`src/logging_config.py` configures every log line as structured JSON (timestamp,
level, module, message, and a `run_id` shared across a whole pipeline run) — greppable
and parseable by a log aggregator, not just readable by a human staring at a terminal
at the moment something breaks.

## What gets logged, and at what level

| Level | When |
|---|---|
| INFO | Pipeline start/end, row counts extracted/loaded, dbt run summary |
| WARNING | A row rejected by validation, a retryable error that succeeded on retry |
| ERROR | A pipeline stage that failed and could not continue |

## Why `run_id` matters

Every log line from one execution of `src/pipeline/run.py` carries the same
`run_id` — filtering logs by that one value reconstructs the full timeline of a
single run, without having to correlate on wall-clock time across log lines that
might otherwise look like they belong to a different run entirely.
