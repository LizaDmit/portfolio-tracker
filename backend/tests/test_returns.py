import pytest
from analytics.returns import daily_returns, total_return, time_weighted_return, growth_index

VALUES = [100, 110, 99, 108.9]
VALUES_NEW = [1000, 1530, 1100]
FLOWS = [0, 500, -400]

def test_daily_returns():
    assert daily_returns(VALUES) == pytest.approx([0.1, -0.1, 0.1])

def test_total_return():
    assert total_return(VALUES) == pytest.approx(0.089)

def test_twr_strips_cash_flows():
    assert time_weighted_return(VALUES_NEW, FLOWS) == pytest.approx(0.0098, abs=0.0001)

def test_growth_index():
    assert growth_index(VALUES_NEW, FLOWS) == pytest.approx([1, 1.03, 1.0098], abs=0.0001)