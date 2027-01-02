import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from datetime import date
from analytics.valuation import portfolio_value, holdings, value_series, cash_flows, prices_in_base
from app.db import get_conn
from analytics.returns import daily_returns, total_return, growth_index, time_weighted_return
from analytics.risk import max_drawdown, annual_volatility, drawdown_series
from app.schemas import TransactionIn

app = FastAPI(title="Portfolio Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.environ.get("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)
@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/summary")
def summary(day: date, base: str = "EUR", conn=Depends(get_conn)):
    value = portfolio_value(conn, day, base)
    if value is None:
        raise HTTPException(status_code=404, detail="No prices for this day")
    return {"day": day, "base": base, "value": value}

@app.get("/holdings")
def get_holdings(day: date, base: str = "EUR", conn=Depends(get_conn)):
    return holdings(conn, day, base)

@app.post("/transactions", status_code=201)
def add_transaction(tx: TransactionIn, conn=Depends(get_conn)):
    if os.environ.get("READ_ONLY") == "true":
        raise HTTPException(status_code=403, detail="This demo is read-only")
    if tx.side == "SELL":
        owned = conn.execute("""
            SELECT COALESCE(SUM(CASE WHEN side = 'BUY' THEN t.quantity ELSE -(t.quantity) END), 0)
            FROM transactions t
            WHERE instrument_id = %s AND trade_date <= %s
        """, (tx.instrument_id, tx.trade_date)).fetchone()[0]
        if owned < tx.quantity:
            raise HTTPException(status_code=400, detail="You can't sell more shares than you own")
    row = conn.execute(
        "INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
        (tx.instrument_id, tx.trade_date, tx.side, tx.quantity, tx.price, tx.fee),
    ).fetchone()
    conn.commit()
    return {"id": row[0]}

@app.get("/performance")
def performance(start: date, end: date, base: str = "EUR", conn=Depends(get_conn)):
    if start > end:
        raise HTTPException(status_code=400, detail="start must be before end")
    series = value_series(conn, start, end, base)
    if len(series) < 3:
        raise HTTPException(status_code=404, detail="Not enough data in this range")
    values = [row["value"] for row in series]
    flows_by_day = cash_flows(conn, start, end, base)
    flows = [flows_by_day.get(row["day"], 0) for row in series]
    index = growth_index(values, flows)
    drawdowns = drawdown_series(index)
    for row, drawdown in zip(series, drawdowns):
        row["drawdown"] = drawdown
    
    spy_by_day = prices_in_base(conn, "SPY", start, end, base)
    benchmark_prices = [spy_by_day.get(row["day"]) for row in series]
    first = benchmark_prices[0]

    for row, growth, price in zip(series, index, benchmark_prices):
        row["portfolio_growth"] = growth
        if first is None or price is None:
            row["benchmark_growth"] = None
        else:
            row["benchmark_growth"] = price/first

    return {
        "series": series,
        "total_return": time_weighted_return(values, flows),
        "max_drawdown": max_drawdown(index),
        "volatility": annual_volatility(daily_returns(index)),
    }

@app.get("/data-health")
def data_health(conn=Depends(get_conn)):
    rows = conn.execute("""
        SELECT i.symbol, q.issue_date, q.check_name, q.details
        FROM quality_issues q
        LEFT JOIN instruments i ON i.id = q.instrument_id
        ORDER BY q.issue_date DESC
    """).fetchall()
    result = []
    for symbol, issue_date, check_name, details in rows:
        result.append({"symbol": symbol, "issue_date": issue_date, "check_name": check_name, "details": details})
    return result

@app.get("/instruments")
def instruments(conn=Depends(get_conn)):
    rows = conn.execute("""
        SELECT i.id, i.symbol
        FROM instruments i
        ORDER BY i.symbol""").fetchall()
    result = []
    for id, symbol in rows:
        result.append({"id": id, "symbol": symbol})
    return result

@app.get("/weekly-summary")
def weekly_summary(base: str = "EUR", conn=Depends(get_conn)):
    row = conn.execute("""
        SELECT week_end, summary_text
        FROM weekly_summaries
        WHERE base_currency = %s
        ORDER BY week_end DESC
        LIMIT 1
    """, (base,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="No summary yet")
    return {"week_end": row[0], "base": base, "text": row[1]}