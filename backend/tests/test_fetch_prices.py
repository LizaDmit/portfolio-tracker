import pandas as pd

from pipeline.fetch_prices import fetch_prices


class FakeTicker:
    def __init__(self, symbol):
        self.symbol = symbol

    def history(self, start, end):
        days = pd.to_datetime(["2026-12-28", "2026-12-29"])
        return pd.DataFrame({"Close": [191.64, float("nan")]}, index=days)


def test_day_without_price_is_skipped(monkeypatch):
    monkeypatch.setattr("pipeline.fetch_prices.yf.Ticker", FakeTicker)
    rows = fetch_prices("SAP.DE", "2026-12-28", "2026-12-30")
    assert rows == [("SAP.DE", "2026-12-28", 191.64)]