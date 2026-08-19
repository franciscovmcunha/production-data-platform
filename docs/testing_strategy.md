# Testing strategy

## Three layers, three different jobs

| Layer | Runs against | Catches |
|---|---|---|
| Unit (`tests/unit/`) | Pure functions, no I/O | Logic errors in `extract`/`load`, in isolation, fast enough to run on every save |
| Integration (`tests/integration/`) | A real containerized PostgreSQL (via `docker-compose`) | Wiring bugs — a unit-tested function that still fails against a real database (wrong types, a missing table, a bad connection string) |
| dbt tests | The transformed data itself | Data quality — schema drift, nulls where there shouldn't be any, broken uniqueness/referential assumptions |

None of these substitute for the others. A pipeline with only unit tests can still
fail the moment it touches a real database; a pipeline with only dbt tests only
notices a problem after bad data has already landed.

## Why integration tests need a real Postgres, not a mock

Mocking the database would only test that the code calls the mock the way the test
expects — it says nothing about whether the actual SQL is valid or whether a real
constraint (a unique index, a foreign key) is violated. `docker-compose.yml` spins up
a real, disposable PostgreSQL for exactly this reason; CI does the same before running
`tests/integration/`.
