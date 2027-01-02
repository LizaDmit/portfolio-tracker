import pytest
from datetime import date
from pipeline.weekly_summary import save_summary
from fastapi.testclient import TestClient
from app.main import app
from app.db import get_conn

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_summary_bad_date(db):
    response = client.get("/summary?day=banana")
    assert response.status_code == 422

def test_summary_no_prices(db):
    app.dependency_overrides[get_conn] = lambda: db
    response = client.get("/summary?day=2026-12-06")
    app.dependency_overrides.clear()
    assert response.status_code == 404
    assert response.json() == {"detail": "No prices for this day"}

def test_summary_hkd(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/summary?day=2026-12-08&base=HKD")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["value"] == pytest.approx(32191.48, abs=0.01)

def test_add_transaction_ok(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.post("/transactions", json={ "instrument_id": 1, "trade_date": "2026-12-09", "side": "BUY", "quantity": 5,
                                                   "price": 238.30, "fee": 1})
    app.dependency_overrides.clear()
    assert response.status_code == 201
    assert response.json()["id"] == 3

def test_add_transaction_bad_side(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.post("/transactions", json={ "instrument_id": 1, "trade_date": "2026-12-09", "side": "HOLD", "quantity": 5,
                                                   "price": 238.30, "fee": 1})
    app.dependency_overrides.clear()
    assert response.status_code == 422

def test_data_health_empty(db):
    app.dependency_overrides[get_conn] = lambda: db
    response = client.get("/data-health")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json() == []

def test_performance_ignores_cash_flows(portfolio):
    portfolio.execute(
        "INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) "
        "VALUES (1, '2026-12-09', 'BUY', 5, 236, 0)"
    )
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/performance?start=2026-12-08&end=2026-12-10")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["total_return"] == pytest.approx(0, abs=0.0001)

def test_performance_ignores_cash_flows_hkd(portfolio):
    portfolio.execute(
        "INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) "
        "VALUES (1, '2026-12-09', 'BUY', 5, 236, 0)"
    )
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/performance?start=2026-12-08&end=2026-12-10&base=HKD")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["total_return"] == pytest.approx(0, abs=0.0001)

def test_instruments(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/instruments")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json() == [ {"id": 1, "symbol": "AAPL"}, {"id": 2, "symbol": "SAP.DE"},]

def test_performance_benchmark(portfolio):
    portfolio.execute("""INSERT INTO instruments (symbol, name_i, currency, asset_type)
        VALUES ('SPY', 'S&P 500 ETF', 'USD', 'etf')""")
    portfolio.execute("""INSERT INTO prices (instrument_id, price_date, close_i, source) VALUES
        (3, '2026-12-08', 500, 'test'),
        (3, '2026-12-09', 510, 'test')""")
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/performance?start=2026-12-08&end=2026-12-10")
    app.dependency_overrides.clear()
    series = response.json()["series"]
    assert series[0]["benchmark_growth"] == pytest.approx(1)
    assert series[1]["benchmark_growth"] == pytest.approx(1.02)
    assert series[2]["benchmark_growth"] == pytest.approx(1.02)

def test_read_only_blocks_new_transactions(portfolio, monkeypatch):
    monkeypatch.setenv("READ_ONLY", "true")
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.post("/transactions", json={
        "instrument_id": 1, "trade_date": "2026-12-09", "side": "BUY",
        "quantity": 5, "price": 236, "fee": 0,
    })
    app.dependency_overrides.clear()
    assert response.status_code == 403

def test_performance_ignores_weekend_cash_flow(portfolio):
    portfolio.execute(
        "INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) "
        "VALUES (1, '2026-12-12', 'BUY', 5, 236, 0)"
    )
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/performance?start=2026-12-08&end=2026-12-15")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["total_return"] == pytest.approx(0, abs=0.0001)

def test_cannot_sell_more_than_owned(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.post("/transactions", json={
        "instrument_id": 1, "trade_date": "2026-12-09", "side": "SELL",
        "quantity": 11, "price": 236, "fee": 0,
    })
    app.dependency_overrides.clear()
    assert response.status_code == 400

def test_can_sell_all_shares(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.post("/transactions", json={
        "instrument_id": 1, "trade_date": "2026-12-09", "side": "SELL",
        "quantity": 10, "price": 236, "fee": 0,
    })
    app.dependency_overrides.clear()
    assert response.status_code == 201

def test_weekly_summary_newest(db):
    save_summary(db, date(2026, 12, 25), "EUR", "new text")
    save_summary(db, date(2026, 12, 18), "EUR", "old text")
    app.dependency_overrides[get_conn] = lambda: db
    response = client.get("/weekly-summary?base=EUR")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["text"] == "new text"


def test_weekly_summary_missing(db):
    app.dependency_overrides[get_conn] = lambda: db
    response = client.get("/weekly-summary?base=USD")
    app.dependency_overrides.clear()
    assert response.status_code == 404