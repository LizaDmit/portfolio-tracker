import pytest
from analytics.risk import max_drawdown

VALUES = [100, 120, 90, 130, 104]

def test_max_drawdown():
    assert max_drawdown(VALUES) == pytest.approx(-0.25)