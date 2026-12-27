import pytest
import math
from analytics.risk import max_drawdown, volatility, annual_volatility, drawdown_series

VALUES = [100, 120, 90, 130, 104]
RETURNS = [0.02, 0, -0.02]

def test_max_drawdown():
    assert max_drawdown(VALUES) == pytest.approx(-0.25)

def test_volatility():
    assert volatility(RETURNS) == pytest.approx(0.02)

def test_annual_volatility():
    assert annual_volatility(RETURNS) == pytest.approx(0.02 * math.sqrt(252))

def test_drawdown_series():
    result = drawdown_series([100, 110, 99, 121])
    assert result == pytest.approx([0, 0, -0.1, 0])