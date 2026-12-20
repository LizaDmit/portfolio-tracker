from fastapi import FastAPI, HTTPException, Depends
from datetime import date
from analytics.valuation import portfolio_value, holdings
from app.db import get_conn
from app.schemas import TransactionIn

app = FastAPI(title="Portfolio Tracker API")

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