import pytest
from analytics.fx_attribution import fx_attribution

def test_fx_attribution():
    result = fx_attribution(100, 110, 8.0, 8.4)
    assert result == pytest.approx((0.10, 0.05, 0.005, 0.155))