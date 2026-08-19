# Production Data Platform

A small, deliberately simple extract-load-transform pipeline, built to demonstrate
what changes between "a pipeline that works" and "a pipeline that's safe to run in
production unattended" — containerization, automated testing at every layer,
CI gating, and logging that actually helps during an incident.

## The question this project answers

Every other project in this portfolio is about pipeline *logic* — sourcing, cleaning,
modeling. This one deliberately uses a small, simple pipeline (extract hotel booking
records → load into PostgreSQL → transform with dbt) so that the actual subject —
production engineering practice — isn't competing with pipeline complexity for
attention.

## What "production-ready" means here, concretely

| Practice | Where |
|---|---|
| Reproducible environment | `Dockerfile`, `docker-compose.yml` (pipeline + PostgreSQL) |
| Unit tests | `tests/unit/` — pipeline functions in isolation |
| Integration tests | `tests/integration/` — the pipeline against a real (containerized) Postgres |
| Data quality tests | `dbt test` — schema, null, uniqueness, referential integrity |
| CI gate | `.github/workflows/ci.yml` — lint + pytest + dbt test + Docker build, on every push |
| Observability | `src/logging_config.py` — structured logs, not print statements |

None of these are enforced by convention — a pull request that fails any of them fails
CI, full stop.

## What's in this repo

| Doc | Covers |
|---|---|
| [`architecture.md`](docs/architecture.md) | The pipeline itself, kept intentionally small |
| [`testing_strategy.md`](docs/testing_strategy.md) | What unit, integration, and dbt tests each cover — and don't |
| [`observability.md`](docs/observability.md) | What gets logged, and at what level, and why |
| [`decisions/`](docs/decisions/) | Short ADRs for the trade-offs that mattered most |

## Stack

Python, pytest, Docker, GitHub Actions, dbt, PostgreSQL, structured logging.

## Status

Pipeline, test, and CI structure are in place; the extract/load logic itself is being
implemented incrementally — see each module's docstring. The CI workflow already
runs against this scaffolding today, so a contribution that breaks the structure
fails immediately, before any pipeline logic is even written.

---

A small real sample of hotel booking data is used locally to exercise the tests under
`data/raw/` — git-ignored, never committed, same as every other project in this set.
