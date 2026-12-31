import pytest
from analytics.pnl import pnl, pnl_in_base

TRADES = [ ("buy", 10, 100), ("buy", 10, 120), ("sell", 5, 130) ]

def test_pnl():
    assert pnl(TRADES, 125) == pytest.approx((100, 225))

def test_pnl_in_base():
    trades = [("buy", 10, 100, 1.00)]
    result = pnl_in_base(trades, 120, 1.25) 
    assert result == pytest.approx((0, -40, -200))