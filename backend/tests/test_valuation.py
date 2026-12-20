from datetime import date
import pytest
from analytics.valuation import portfolio_value

def test_portfolio_value_eur(db):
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
        ('2026-12-08', 'EUR', 'USD', 1.057)""")

    assert portfolio_value(db, date(2026, 12, 8), "EUR") == pytest.approx(3914.33, abs=0.01)