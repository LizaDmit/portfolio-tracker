WITH with_prev AS (
  SELECT instrument_id, price_date, close_i,
         LAG(p.close_i) OVER (PARTITION BY instrument_id ORDER BY p.price_date) AS prev_close
  FROM prices p
)
SELECT instrument_id, price_date, close_i, prev_close
FROM with_prev
WHERE prev_close = close_i
ORDER BY instrument_id, price_date;