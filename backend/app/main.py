from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from datetime import date
from analytics.valuation import portfolio_value, holdings, value_series, cash_flow
from app.db import get_conn
from analytics.returns import daily_returns, total_return, growth_index, time_weighted_return
from analytics.risk import max_drawdown, annual_volatility, drawdown_series
from app.schemas import TransactionIn

app = FastAPI(title="Portfolio Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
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
    flows = [cash_flow(conn, row["day"], base) for row in series]
    index = growth_index(values, flows)
    drawdowns = drawdown_series(index)
    for row, drawdown in zip(series, drawdowns):
        row["drawdown"] = drawdown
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