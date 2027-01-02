from datetime import timedelta
from analytics.valuation import holdings


def weekly_facts(conn, end, base="EUR"):
    start = end - timedelta(days=7)
    before = {}
    for h in holdings(conn, start, base):
        before[h["symbol"]] = h["realised"] + h["unrealised"]

    drivers = []
    for h in holdings(conn, end, base):
        profit_now = h["realised"] + h["unrealised"]
        profit_before = before.get(h["symbol"], 0)
        drivers.append({"symbol": h["symbol"], "profit": round(profit_now - profit_before, 2)})

    total = 0
    for d in drivers:
        total += d["profit"]
    return {"start": start, "end": end, "base": base, "total_profit": round(total, 2), "drivers": drivers}