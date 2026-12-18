WITH with_prev AS (
  SELECT i.symbol,
         p.price_date,
         p.close_i,
         LAG(p.close_i) OVER (PARTITION BY i.symbol ORDER BY p.price_date) AS prev_close
  FROM prices p
  JOIN instruments i ON p.instrument_id = i.id
)
SELECT symbol,
       price_date,
       close_i,
       prev_close,
       ROUND((close_i - prev_close) / prev_close * 100, 2) AS pct_change
FROM with_prev
ORDER BY symbol, price_date;