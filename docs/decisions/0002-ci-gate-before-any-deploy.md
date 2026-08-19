# 0002 — CI must pass before anything is considered deployable

## Context
This pipeline has four kinds of checks (lint, unit tests, integration tests, dbt
tests) that could each be run manually, on the honor system, before a change is
considered done.

## Decision
`.github/workflows/ci.yml` runs all four automatically on every push and pull
request; none of them are optional or manual. A red CI run means the change is not
deployable, independent of what anyone believes about it.

## Why
A check that's "supposed to be run manually before merging" is a check that
eventually gets skipped under time pressure, and the one time it's skipped is
usually the time it would have caught something real. Automating the gate removes
the judgment call about whether skipping it is safe this one time.

## Trade-off accepted
Every push waits on the full CI run (lint + pytest + dbt test + Docker build) before
merge is safe to consider — slower feedback than trusting a manual check, in exchange
for a gate nobody can quietly skip.
