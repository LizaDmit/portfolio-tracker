# Portfolio Tracker

A web app that monitors an investment portfolio, accounting for both stock price movements and exchange rate changes.

**[Open the live app](https://portfolio-tracker-frontend-seven.vercel.app)** (sample trades, read-only)

## What it does

- **Daily data:** downloads stock prices and exchange rates after each trading day and saves them in PostgreSQL. Running it twice doesn't create duplicates.
- **Data checks:** looks for missing days, prices that didn't change since the day before, and jumps of more than 25% in a day.
- **Calculations:** portfolio value in EUR, USD or HKD, return, volatility and biggest drop from a peak. Buying or selling shares doesn't count as a gain or loss.
- **Dashboard:** shows the portfolio in EUR, compares it with SPY (an S&P 500 fund), and lists the current holdings and any data problems found.

## How it works

```mermaid
flowchart LR
  yahoo[Yahoo Finance: prices]
  ecb[Frankfurter: exchange rates]
  pipeline[Python pipeline, runs daily on GitHub Actions]
  db[(PostgreSQL on Neon)]
  api[FastAPI on Vercel]
  web[Next.js dashboard on Vercel]

  yahoo --> pipeline
  ecb --> pipeline
  pipeline --> db
  db --> api
  api --> web
```

## Run locally

Requirements: Docker Desktop and [uv](https://docs.astral.sh/uv/).

```bash
cp .env.example .env          # then set your own password in .env
docker compose up -d          # start Postgres
cd backend && uv run --env-file ../.env pytest -v   # run the tests
```

## Tech

Python 3.13, PostgreSQL 18, Docker Compose, pytest, uv.
