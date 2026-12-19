def pnl(trades, current_price):
    shares = 0
    cost = 0 
    realised = 0
    for side, qty, price in trades:
        if side == "buy":
            shares += qty
            cost += qty*price
        else:
            avg = cost/shares
            realised += qty*(price - avg)
            shares -= qty
            cost -= qty*avg
    unrealised = current_price*shares - cost
    return realised, unrealised