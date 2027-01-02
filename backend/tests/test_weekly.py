from datetime import date
from analytics.weekly import weekly_facts


def test_weekly_facts(portfolio):
    portfolio.execute("""INSERT INTO prices (instrument_id, price_date, close_i, source) VALUES
        (1, '2026-12-15', 240.00, 'test'),
        (2, '2026-12-15', 212.00, 'test')""")
    portfolio.execute("""INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) VALUES
        ('2026-12-15', 'EUR', 'USD', 1.05)""")

    facts = weekly_facts(portfolio, date(2026, 12, 15))

    assert facts["drivers"] == [
        {"symbol": "AAPL", "profit": 52.98},
        {"symbol": "SAP.DE", "profit": 14.40},
    ]
    assert facts["total_profit"] == 67.38