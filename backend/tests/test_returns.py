import pytest
from analytics.returns import daily_returns, total_return

VALUES = [100, 110, 99, 108.9]

def test_daily_returns():
    assert daily_returns(VALUES) == pytest.approx([0.1, -0.1, 0.1])

def test_total_return():
    assert total_return(VALUES) == pytest.approx(0.089)