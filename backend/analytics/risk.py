import math
import statistics

TRADING_DAYS = 252

def volatility(returns):
    return statistics.stdev(returns)

def annual_volatility(returns):
    return volatility(returns) * math.sqrt(TRADING_DAYS)

def drawdown_series(values):
    peak = values[0]
    res = []
    for v in values:
        peak = max(v, peak)
        drawdown = v/peak - 1
        res.append(drawdown)
    return res

def max_drawdown(values):
    return min(drawdown_series(values))
