def max_drawdown(values):
    peak = values[0]
    worst = 0
    for v in values:
        peak = max(v, peak)
        drawdown = v/peak - 1
        worst = min(drawdown, worst)
    return worst