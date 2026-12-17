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
SELECT * FROM daily_changes
ORDER BY instrument_id, trade_date;