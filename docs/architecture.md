# Architecture

## The pipeline, deliberately small

```
data/raw/ (CSV)  →  src/pipeline/extract.py  →  src/pipeline/load.py  →  PostgreSQL
                                                                              │
                                                                     dbt (models/staging → models/marts)
```

`src/pipeline/run.py` is the single entry point that calls extract → load in order,
wrapped in the logging configured by `src/logging_config.py`. dbt runs as a separate
step after `run.py` completes — not because it's less important, but because keeping
"get raw data into Postgres" and "transform what's in Postgres" as two independently
runnable steps makes each one independently testable and independently re-runnable.

## Why this project's pipeline is intentionally thin

The other projects in this portfolio demonstrate pipeline *logic* — schema resolution,
identity resolution, distributed processing, lakehouse governance. This one holds
logic complexity constant and varies engineering maturity instead: the same
extract → load → transform shape, but with tests, containerization, and CI wrapped
around it. That contrast is the point.
