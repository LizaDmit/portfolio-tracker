def fx_attribution(price_start, price_end, fx_start, fx_end):
    price_return = price_end/price_start - 1
    fx_return = fx_end/fx_start - 1
    total_return = (1 + price_return)*(1 + fx_return) - 1
    cross = total_return - price_return - fx_return
    return price_return, fx_return, cross, total_return