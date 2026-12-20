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
JOIN prices p ON p.instrument_id = h.instrument_id AND p.price_date = %s
LEFT JOIN fx_rates fx ON fx.base_currency = 'EUR'
                     AND fx.quote_currency = i.currency
                     AND fx.rate_date = %s
LEFT JOIN fx_rates b ON b.base_currency = 'EUR'
                    AND b.quote_currency = %s
                    AND b.rate_date = %s
"""

def portfolio_value(conn, day, base="EUR"):
    row = conn.execute(QUERY, (day, day, day, base, day)).fetchone()

    if row[0] is None:
        return None
    return float(row[0])