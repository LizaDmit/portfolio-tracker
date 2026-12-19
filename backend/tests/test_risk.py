import pytest
import math
from analytics.risk import max_drawdown, volatility, annual_volatility

VALUES = [100, 120, 90, 130, 104]
RETURNS = [0.02, 0, -0.02]

def test_max_drawdown():
    assert max_drawdown(VALUES) == pytest.approx(-0.25)

def test_volatility():
    assert volatility(RETURNS) == pytest.approx(0.02)

def test_annual_volatility():
    assert annual_volatility(RETURNS) == pytest.approx(0.02 * math.sqrt(252))