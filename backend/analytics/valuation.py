from datetime import date, timedelta
from analytics.pnl import pnl_in_base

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
SELECT i.symbol, h.qty, p.close_i, h.qty * p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1),
                                            COALESCE(fx.rate, 1) / COALESCE(b.rate, 1)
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

SERIES_QUERY = """
WITH days AS (
    SELECT d::date AS day
    FROM generate_series(%s::date, %s::date, interval '1 day') AS d
    WHERE EXTRACT(ISODOW FROM d) < 6
)
SELECT days.day,
       SUM(CASE WHEN t.side = 'BUY' THEN t.quantity ELSE -(t.quantity) END
           * p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1))
FROM days
JOIN transactions t ON t.trade_date <= days.day
JOIN instruments i ON i.id = t.instrument_id
JOIN prices p ON p.instrument_id = i.id
             AND p.price_date = (SELECT MAX(price_date) FROM prices
                                 WHERE instrument_id = i.id AND price_date <= days.day)
LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                     AND fx.quote_currency = i.currency
                     AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                         WHERE base_currency = 'EUR'
                                           AND quote_currency = i.currency
                                           AND rate_date <= days.day)
LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                    AND b.quote_currency = %s
                    AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                       WHERE base_currency = 'EUR'
                                         AND quote_currency = b.quote_currency
                                         AND rate_date <= days.day)
GROUP BY days.day
ORDER BY days.day
"""

def portfolio_value(conn, day, base="EUR"):
    row = conn.execute(QUERY, (day, day, day, base, day)).fetchone()

    if row[0] is None:
        return None
    return float(row[0])

def holdings(conn, day, base="EUR"):
    rows = conn.execute(QUERY_H, (day, day, day, base, day)).fetchall()
    trades = trades_with_rates(conn, day, base)

    result = []
    for symbol, qty, close, value, rate in rows:
        realised, unrealised, currency = pnl_in_base(trades[symbol], float(close), float(rate))
        result.append({
            "symbol": symbol,
            "quantity": float(qty),
            "close": float(close),
            "value": float(value),
            "realised": realised,
            "unrealised": unrealised,
            "currency": currency,
        })
    return result

def value_series(conn, start, end, base="EUR"):
    rows = conn.execute(SERIES_QUERY, (start, end, base)).fetchall()
    result = []
    for day, value in rows:
        result.append({"day": day, "value": float(value)})
    return result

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



def cash_flows(conn, start, end, base="EUR"):
    rows = conn.execute("""
        SELECT t.trade_date + CASE EXTRACT(ISODOW FROM t.trade_date)
                          WHEN 6 THEN 2
                          WHEN 7 THEN 1
                          ELSE 0
                      END AS flow_day,
               SUM(CASE WHEN t.side = 'BUY' THEN t.quantity * t.price + t.fee ELSE -(t.quantity * t.price - t.fee) END
                   / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1))
        FROM transactions t
        JOIN instruments i ON i.id = t.instrument_id
        LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                             AND fx.quote_currency = i.currency
                             AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                                 WHERE base_currency = 'EUR'
                                                   AND quote_currency = i.currency
                                                   AND rate_date <= t.trade_date)
        LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                            AND b.quote_currency = %s
                            AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                               WHERE base_currency = 'EUR'
                                                 AND quote_currency = b.quote_currency
                                                 AND rate_date <= t.trade_date)
        WHERE t.trade_date BETWEEN %s AND %s
        GROUP BY flow_day
    """, (base, start, end)).fetchall()
    result = {}
    for day, amount in rows:
        result[day] = float(amount)
    return result


def prices_in_base(conn, symbol, start, end, base="EUR"):
    rows = conn.execute("""
        WITH days AS (
            SELECT d::date AS day
            FROM generate_series(%s::date, %s::date, interval '1 day') AS d
        )
        SELECT days.day, p.close_i / COALESCE(fx.rate, 1) * COALESCE(b.rate, 1)
        FROM days
        JOIN instruments i ON i.symbol = %s
        JOIN prices p ON p.instrument_id = i.id
                     AND p.price_date = (SELECT MAX(price_date) FROM prices
                                         WHERE instrument_id = i.id AND price_date <= days.day)
        LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                             AND fx.quote_currency = i.currency
                             AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                                 WHERE base_currency = 'EUR'
                                                   AND quote_currency = i.currency
                                                   AND rate_date <= days.day)
        LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                            AND b.quote_currency = %s
                            AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                               WHERE base_currency = 'EUR'
                                                 AND quote_currency = b.quote_currency
                                                 AND rate_date <= days.day)
    """, (start, end, symbol, base)).fetchall()
    result = {}
    for day, price in rows:
        result[day] = float(price)
    return result

def trades_with_rates(conn, day, base="EUR"):
    rows = conn.execute("""
        SELECT i.symbol, LOWER(t.side), t.quantity, t.price,
               COALESCE(fx.rate, 1) / COALESCE(b.rate, 1)            
        FROM transactions t
        JOIN instruments i ON i.id = t.instrument_id
        LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                             AND fx.quote_currency = i.currency
                             AND fx.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                                 WHERE base_currency = 'EUR'
                                                   AND quote_currency = i.currency
                                                   AND rate_date <= t.trade_date)   
        LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                            AND b.quote_currency = %s
                            AND b.rate_date = (SELECT MAX(rate_date) FROM fx_rates
                                               WHERE base_currency = 'EUR'
                                                 AND quote_currency = b.quote_currency
                                                 AND rate_date <= t.trade_date)    
        WHERE t.trade_date <= %s
        ORDER BY t.trade_date, t.id                                     
    """, (base, day)).fetchall()                      
    result = {}
    for symbol, side, qty, price, rate in rows:
        if symbol not in result:
            result[symbol] = []
        result[symbol].append((side, float(qty), float(price), float(rate)))
    return result