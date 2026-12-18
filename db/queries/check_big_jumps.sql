WITH with_prev AS (
    SELECT instrument_id, price_date, close_i,
         LAG(p.close_i) OVER (PARTITION BY instrument_id ORDER BY p.price_date) AS prev_close
  FROM prices p
),
changes AS (
  SELECT instrument_id, price_date, close_i, prev_close,
        (close_i - prev_close)/prev_close  AS change
  FROM with_prev
)
SELECT instrument_id, price_date, close_i, prev_close, change
FROM changes
WHERE ABS(change) > 0.25
ORDER BY instrument_id, price_date;