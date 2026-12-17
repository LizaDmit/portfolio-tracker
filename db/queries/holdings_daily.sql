WITH days AS (
  SELECT generate_series(DATE '2026-12-01', DATE '2026-12-11', INTERVAL '1 day')::date AS day
),
grid AS (
  SELECT d.day, i.id AS instrument_id, i.symbol
  FROM days d
  CROSS JOIN instruments i
)
SELECT * FROM grid
ORDER BY symbol, day;