# 0001 — Containerize the pipeline and its database dependency

## Context
"Works on my machine" is a real risk for any pipeline with a database dependency —
a different local PostgreSQL version, a missing system library, or a Python version
mismatch can all produce a pipeline that passes locally and fails elsewhere.

## Decision
The pipeline runs in a Docker image (`Dockerfile`); `docker-compose.yml` runs that
image alongside a matching PostgreSQL container for both local development and CI.

## Why
Docker Compose gives local development, CI, and (eventually) a real deployment the
exact same environment definition — the same Python version, the same PostgreSQL
version, the same dependency versions — so "it passed CI" and "it works when
deployed" stop being two separate claims that can silently drift apart.

## Trade-off accepted
Local development requires Docker running, even for a quick pipeline run — a
reasonable cost for eliminating an entire class of environment-mismatch bugs.
