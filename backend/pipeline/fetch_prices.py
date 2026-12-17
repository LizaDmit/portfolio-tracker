import yfinance as yf


def fetch_prices(symbol, start, end):
    if df.empty:
        raise ValueError(f"no prices for {symbol}")
    
    df = yf.Ticker(symbol).history(start=start, end=end)
    rows = []
    for day, close in zip(df.index.strftime("%Y-%m-%d"), df["Close"]):
        rows.append((symbol, day, float(close)))
    if not rows:
        raise ValueError(f"no prices for {symbol}")
    
    return rows

def main():
    print(fetch_prices("AAPL", "2026-12-07", "2026-12-12"))

if __name__ == "__main__":
    main()