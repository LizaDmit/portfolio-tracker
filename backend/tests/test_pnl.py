import pytest
from analytics.pnl import pnl

TRADES = [ ("buy", 10, 100), ("buy", 10, 120), ("sell", 5, 130) ]

def test_pnl():
    assert pnl(TRADES, 125) == pytest.approx((100, 225))