WITH days AS (
  SELECT generate_series(DATE '2026-12-01', DATE '2026-12-11', INTERVAL '1 day')::date AS day
),
grid AS (
  SELECT d.day, i.id AS instrument_id, i.symbol
  FROM days d
  CROSS JOIN instruments i
),
daily_changes AS (
  SELECT instrument_id, trade_date,
         SUM(CASE WHEN side = 'SELL'  THEN -quantity ELSE quantity END) AS qty_change
  FROM transactions
  GROUP BY instrument_id, trade_date
)
SELECT g.day, g.symbol,
       SUM(COALESCE(c.qty_change, 0))
         OVER (PARTITION BY g.instrument_id ORDER BY g.day) AS holding
FROM grid g
LEFT JOIN daily_changes c
  ON c.instrument_id = g.instrument_id AND c.trade_date = g.day
ORDER BY g.symbol, g.day;