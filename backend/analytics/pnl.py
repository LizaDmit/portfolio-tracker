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

def pnl_in_base(trades, price_now, rate_now):
    local_trades = []
    base_trades = []
    for side, qty, price, rate in trades:
        local_trades.append((side, qty, price))
        base_trades.append((side, qty, price/rate))            
    realised_local, unrealised_local = pnl(local_trades, price_now)
    realised, unrealised = pnl(base_trades, price_now/rate_now) 
    stock_part = unrealised_local/rate_now
    currency = unrealised - stock_part
    return realised, unrealised, currency