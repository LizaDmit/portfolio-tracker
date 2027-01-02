# Portfolio Tracker

A web app that monitors an investment portfolio, accounting for both stock price movements and exchange rate changes.

**[Open the live app](https://portfolio-tracker-frontend-seven.vercel.app)** (sample trades, read-only)

## What it does

- **Daily data:** downloads stock prices and exchange rates after each trading day and saves them in PostgreSQL. Running it twice doesn't create duplicates.
- **Data checks:** looks for missing days, prices that didn't change since the day before, and jumps of more than 25% in a day.
- **Calculations:** portfolio value in EUR, USD or HKD, profit and loss, currency effect, return, volatility and biggest drop from a peak. Buying or selling shares doesn't count as a gain or loss.
- **Weekly summary:** every Sunday an LLM turns last week's results into 2-3 sentences. A check rejects any text with a number that isn't in the calculated results.
- **Dashboard:** shows the portfolio in EUR, USD or HKD, compares it with SPY (an S&P 500 fund), splits each stock's profit into stock price and currency, and lists the current holdings and any data problems found.

## Screenshots

![Dashboard with portfolio value, return and a currency switch](docs/dashboard.png)

![Comparison with the S&P 500, drop from the peak, profit and loss, and holdings](docs/profit-and-holdings.png)

![Data health page with a list of missing prices](docs/data-health.png)

## How it works

```mermaid
flowchart LR
  yahoo[Yahoo Finance: prices]
  ecb[Frankfurter: exchange rates]
  pipeline[Python pipeline, runs daily on GitHub Actions]
  db[(PostgreSQL on Neon)]
  summary[Weekly summary job on GitHub Actions]
  llm[LLM: writes the text]
  api[FastAPI on Vercel]
  web[Next.js dashboard on Vercel]

  yahoo --> pipeline
  ecb --> pipeline
  pipeline --> db
  db --> summary
  summary --> llm
  llm --> summary
  summary --> db
  db --> api
  api --> web
```

## Run locally

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/).

```bash
git clone https://github.com/LizaDmit/portfolio-tracker.git
cd portfolio-tracker
cp .env.example .env
docker compose up -d --build
```

Open http://localhost:3000 for the dashboard and http://localhost:8000/docs for the API.

## Run the tests

You also need [uv](https://docs.astral.sh/uv/). The tests use their own database, so create it once:

```bash
docker compose exec db createdb -U portfolio portfolio_test
docker compose exec -T db psql -U portfolio -d portfolio_test < db/schema.sql
cd backend
uv run --env-file ../.env pytest -v
```

## Design decisions

- **Safe to run again:** the daily job loads the last 7 days. Existing rows are updated, not duplicated, so a failed day is filled in by the next run.
- **Missing prices:** on weekends and holidays the app uses the last known price and exchange rate.
- **Fair return:** the return is time-weighted, so adding or taking out money doesn't look like a gain or loss.
- **One place for calculations:** all numbers are calculated and tested in the backend. The dashboard only shows them.
- **The LLM never calculates:** it only gets finished numbers. If its text contains any other number, the job asks again, up to 3 times, and then stops without saving. The check doesn't see whether a number is next to the right stock.
- **Tests without internet:** the tests use fake downloads, so they don't fail when Yahoo Finance is down.
- **Read-only demo:** the live link is public, so the API refuses new transactions there.

## What I'd add next

- A calendar of market holidays, because the missing-day check also flags them.

## Tech

Python, PostgreSQL, FastAPI, Next.js, TypeScript, Docker, GitHub Actions, pytest.
