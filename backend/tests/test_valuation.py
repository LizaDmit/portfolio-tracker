from datetime import date
import pytest
from analytics.valuation import portfolio_value, holdings


def test_portfolio_value_eur(portfolio):
    assert portfolio_value(portfolio, date(2026, 12, 8), "EUR") == pytest.approx(3914.33, abs=0.01)


def test_portfolio_value_hkd(portfolio):
    assert portfolio_value(portfolio, date(2026, 12, 8), "HKD") == pytest.approx(32191.48, abs=0.01)

def test_holdings_eur(portfolio):
    rows = holdings(portfolio, date(2026, 12, 8), "EUR")
    assert [r["symbol"] for r in rows] == ["AAPL", "SAP.DE"]
    assert rows[0]["quantity"] == 10
    assert rows[0]["value"] == pytest.approx(2232.73, abs=0.01)
    assert rows[1]["value"] == pytest.approx(1681.60, abs=0.01)

def test_carries_forward_missing_price(portfolio):
    portfolio.execute(
        "INSERT INTO prices (instrument_id, price_date, close_i, source) "
        "VALUES ((SELECT id FROM instruments WHERE symbol = 'AAPL'), '2026-12-09', 238.30, 'test')")
    portfolio.execute(
        "INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) "
        "VALUES ('2026-12-09', 'EUR', 'USD', 1.0530)")
    assert portfolio_value(portfolio, date(2026, 12, 9), "EUR") == pytest.approx(3944.66, abs=0.01)