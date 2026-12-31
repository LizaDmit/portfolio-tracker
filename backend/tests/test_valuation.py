from datetime import date
import pytest
from analytics.valuation import portfolio_value, holdings, cash_flow, price_in_base, value_series, cash_flows, prices_in_base, trades_with_rates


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

def test_cash_flow_buy_and_sell(portfolio):
    portfolio.execute(
        "INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) "
        "VALUES ('2026-12-10', 'EUR', 'USD', 1.0490)"
    )
    portfolio.execute( 
        "INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) VALUES "
        "((SELECT id FROM instruments WHERE symbol = 'AAPL'), '2026-12-10', 'BUY', 5, 235, 1), "
        "((SELECT id FROM instruments WHERE symbol = 'AAPL'), '2026-12-10', 'SELL', 6, 240, 1)"
    )
    assert cash_flow(portfolio, date(2026, 12, 10), "EUR") == pytest.approx(-250.71, abs=0.01)

def test_carries_forward_missing_fx(portfolio):
    assert portfolio_value(portfolio, date(2026, 12, 9), "EUR") == pytest.approx(3914.33, abs=0.01)

def test_price_in_base(portfolio):
    day = date(2026, 12, 8)
    assert price_in_base(portfolio, "AAPL", day, "EUR") == pytest.approx(223.27, abs=0.01)
    assert price_in_base(portfolio, "AAPL", day, "HKD") == pytest.approx(1836.20, abs=0.01)

def test_holdings_carries_forward(portfolio):
    rows = holdings(portfolio, date(2026, 12, 9), "EUR")
    assert len(rows) == 2
    assert rows[0]["value"] == pytest.approx(2232.73, abs=0.01)

def test_value_series_matches_single_days(portfolio):
    series = value_series(portfolio, date(2026, 12, 8), date(2026, 12, 14), "HKD")
    assert len(series) == 5
    for row in series:
        assert row["value"] == pytest.approx(portfolio_value(portfolio, row["day"], "HKD"))

def test_cash_flows_matches_single_days(portfolio):
    flows = cash_flows(portfolio, date(2026, 12, 1), date(2026, 12, 8), "HKD")
    assert list(flows) == [date(2026, 12, 1)]
    assert flows[date(2026, 12, 1)] == pytest.approx(cash_flow(portfolio, date(2026, 12, 1), "HKD"))


def test_prices_in_base_matches_single_days(portfolio):
    prices = prices_in_base(portfolio, "AAPL", date(2026, 12, 7), date(2026, 12, 9), "HKD")
    assert list(prices) == [date(2026, 12, 8), date(2026, 12, 9)]
    for day in prices:
        assert prices[day] == pytest.approx(price_in_base(portfolio, "AAPL", day, "HKD"))

def test_trades_with_rates(portfolio):
    portfolio.execute("""INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) VALUES
        ('2026-12-01', 'EUR', 'USD', 1.25),
        ('2026-12-01', 'EUR', 'HKD', 10)""")
    eur = trades_with_rates(portfolio, date(2026, 12, 8), "EUR")
    hkd = trades_with_rates(portfolio, date(2026, 12, 8), "HKD")
    assert eur["AAPL"] == [("buy", 10, 230, 1.25)]
    assert eur["SAP.DE"] == [("buy", 8, 205, 1)]   
    assert hkd["AAPL"] == [("buy", 10, 230, 0.125)]   

def test_holdings_profit(portfolio):
    portfolio.execute("""INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) VALUES
        ('2026-12-01', 'EUR', 'USD', 1.25),
        ('2026-12-10', 'EUR', 'USD', 1.00)""")
    portfolio.execute("""INSERT INTO prices (instrument_id, price_date, close_i, source) VALUES
        (1, '2026-12-10', 240, 'test')""")
    aapl = holdings(portfolio, date(2026, 12, 10), "EUR")[0]
    assert aapl["realised"] == pytest.approx(0)
    assert aapl["unrealised"] == pytest.approx(560)
    assert aapl["currency"] == pytest.approx(460)  