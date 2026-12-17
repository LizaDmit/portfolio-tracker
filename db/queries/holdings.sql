SELECT i.symbol,
       SUM(CASE WHEN t.side = 'SELL' THEN -t.quantity ELSE t.quantity END) AS holding
FROM transactions t
JOIN instruments i ON i.id = t.instrument_id
GROUP BY i.symbol
ORDER BY i.symbol;