from datetime import date, timedelta

QUERY = """
WITH holdings AS (
    SELECT instrument_id,
           SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS qty
    FROM transactions
    WHERE trade_date <= %s
    GROUP BY instrument_id
)
SELECT SUM(h.qty * p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1))
FROM holdings h
JOIN instruments i ON i.id = h.instrument_id
JOIN prices p ON p.instrument_id = h.instrument_id AND p.price_date = (SELECT MAX(price_date) FROM prices 
                                                    WHERE instrument_id =  h.instrument_id AND price_date <= %s)
LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                     AND fx.quote_currency = i.currency
                     AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                         WHERE base_currency = 'EUR'
                                           AND quote_currency = i.currency
                                           AND rate_date <= %s)
LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                    AND b.quote_currency = %s
                    AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                       WHERE base_currency = 'EUR'
                                         AND quote_currency = b.quote_currency
                                         AND rate_date <= %s)
"""

QUERY_H = """
WITH holdings AS (
    SELECT instrument_id,
        SUM(CASE WHEN side = 'BUY' THEN quantity ELSE -quantity END) AS qty
    FROM transactions
    WHERE trade_date <= %s
    GROUP BY instrument_id
)
SELECT i.symbol, h.qty, p.close_i, h.qty * p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1)
FROM holdings h
JOIN instruments i ON i.id = h.instrument_id
JOIN prices p ON p.instrument_id = h.instrument_id
             AND p.price_date = (SELECT MAX(price_date) FROM prices
                                 WHERE instrument_id = h.instrument_id AND price_date <= %s)
LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                    AND fx.quote_currency = i.currency
                    AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                         WHERE base_currency = 'EUR'
                                           AND quote_currency = i.currency
                                           AND rate_date <= %s)
LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                    AND b.quote_currency = %s
                    AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                       WHERE base_currency = 'EUR'
                                         AND quote_currency = b.quote_currency
                                         AND rate_date <= %s)
ORDER BY i.symbol
"""

def portfolio_value(conn, day, base="EUR"):
    row = conn.execute(QUERY, (day, day, day, base, day)).fetchone()

    if row[0] is None:
        return None
    return float(row[0])

def holdings(conn, day, base="EUR"):
    rows = conn.execute(QUERY_H, (day, day, day, base, day)).fetchall()

    result = []
    for symbol, qty, close, value in rows:
        result.append({
            "symbol": symbol,
            "quantity": float(qty),
            "close": float(close),
            "value": float(value),
        })
    return result

def value_series(conn, start, end, base="EUR"):
    day = start
    res = []
    while day <= end:
        temp = portfolio_value(conn, day, base)
        if temp is not None and day.weekday() not in (5,6):
            res.append({"day": day, "value": temp})
        day += timedelta(days=1)
    return res

def cash_flow(conn, day, base):
    row = conn.execute("""
        SELECT COALESCE(SUM(
            CASE WHEN t.side = 'BUY' THEN t.quantity * t.price + t.fee ELSE -(t.quantity * t.price - t.fee) END
            / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1)
        ), 0)
        FROM transactions t
        JOIN instruments i ON i.id = t.instrument_id
        LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                     AND fx.quote_currency = i.currency
                     AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                         WHERE base_currency = 'EUR'
                                           AND quote_currency = i.currency
                                           AND rate_date <= %s)
        LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                            AND b.quote_currency = %s
                            AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                            WHERE base_currency = 'EUR'
                                                AND quote_currency = b.quote_currency
                                                AND rate_date <= %s)
        WHERE t.trade_date = %s
    """, (day, base, day, day)).fetchone()
    return float(row[0])


def price_in_base(conn, symbol, day, base="EUR"):
    row = conn.execute("""
        SELECT p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1)
        FROM instruments i
        JOIN prices p ON p.instrument_id = i.id
                     AND p.price_date = (SELECT MAX(price_date) FROM prices
                                         WHERE instrument_id = i.id AND price_date <= %s)
        LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                             AND fx.quote_currency = i.currency
                             AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                                 WHERE base_currency = 'EUR'
                                                   AND quote_currency = i.currency
                                                   AND rate_date <= %s)
        LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                            AND b.quote_currency = %s
                            AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                               WHERE base_currency = 'EUR'
                                                 AND quote_currency = b.quote_currency
                                                 AND rate_date <= %s)
        WHERE i.symbol = %s
    """, (day, day, base, day, symbol)).fetchone()
    if row is None:
        return None
    return float(row[0])