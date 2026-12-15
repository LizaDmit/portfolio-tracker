# Portfolio Tracker

A web app that tracks a multi-currency investment portfolio (demo data only), with a daily price and FX data pipeline, data-quality checks, tested analytics, a FastAPI backend and a Next.js dashboard.

**Status:** Day 1, setup (Postgres in Docker, Python project skeleton, first test).

## Run locally

Requirements: Docker Desktop and [uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env          # then set your own password in .env
docker compose up -d          # start Postgres
cd backend && uv run --env-file ../.env pytest -v   # run the tests
```

## Tech

Python 3.13, PostgreSQL 18, Docker Compose, pytest, uv.
