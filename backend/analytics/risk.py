import math
import statistics

TRADING_DAYS = 252

def volatility(returns):
    return statistics.stdev(returns)

def annual_volatility(returns):
    return volatility(returns) * math.sqrt(TRADING_DAYS)

def max_drawdown(values):
    peak = values[0]
    worst = 0
    for v in values:
        peak = max(v, peak)
        drawdown = v/peak - 1
        worst = min(drawdown, worst)
    return worst

