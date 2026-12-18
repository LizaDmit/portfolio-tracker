WITH days AS (
  SELECT d::date AS day
  FROM generate_series('2026-12-01'::date, '2026-12-11'::date, interval '1 day') AS d
  WHERE EXTRACT(ISODOW FROM d) BETWEEN 1 AND 5
),
grid AS (
  SELECT i.id AS instrument_id, i.symbol, days.day
  FROM instruments i
  CROSS JOIN days
)
SELECT g.instrument_id, g.symbol, g.day
FROM grid g
LEFT JOIN prices p
  ON g.instrument_id = p.instrument_id AND g.day = p.price_date
WHERE p.instrument_id IS NULL
ORDER BY g.symbol, g.day;