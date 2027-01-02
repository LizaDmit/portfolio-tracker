import os
import psycopg
import pytest

@pytest.fixture
def portfolio(db):
    """10 AAPL (USD) + 8 SAP.DE (EUR), prices and FX on 2026-12-08."""
    db.execute("""INSERT INTO instruments (symbol, name_i, currency, asset_type) VALUES
        ('AAPL', 'Apple', 'USD', 'stock'),
        ('SAP.DE', 'SAP', 'EUR', 'stock')""")
    db.execute("""INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) VALUES
        (1, '2026-12-01', 'BUY', 10, 230, 0),
        (2, '2026-12-01', 'BUY', 8, 205, 0)""")
    db.execute("""INSERT INTO prices (instrument_id, price_date, close_i, source) VALUES
        (1, '2026-12-08', 236.00, 'test'),
        (2, '2026-12-08', 210.20, 'test')""")
    db.execute("""INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) VALUES
        ('2026-12-08', 'EUR', 'USD', 1.057),
        ('2026-12-08', 'EUR', 'HKD', 8.224)""")
    db.commit()
    return db

@pytest.fixture
def db(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", os.environ["TEST_DATABASE_URL"])
    conn = psycopg.connect(os.environ["TEST_DATABASE_URL"])
    conn.execute(
        "TRUNCATE weekly_summaries, quality_issues, prices, fx_rates, transactions, "
        "pipeline_runs, instruments RESTART IDENTITY CASCADE"
    )
    conn.commit()
    yield conn
    conn.close()