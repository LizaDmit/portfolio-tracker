from fastapi import FastAPI, HTTPException, Depends
from datetime import date
from analytics.valuation import portfolio_value
from app.db import get_conn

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
