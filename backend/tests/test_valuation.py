from datetime import date
import pytest
from analytics.valuation import portfolio_value, holdings


def test_portfolio_value_eur(portfolio):
    assert portfolio_value(portfolio, date(2026, 12, 8), "EUR") == pytest.approx(3914.33, abs=0.01)


def test_portfolio_value_hkd(portfolio):
    assert portfolio_value(portfolio, date(2026, 12, 8), "HKD") == pytest.approx(32191.48, abs=0.01)