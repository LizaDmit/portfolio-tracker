-- Demo data for the portfolio tracker (fake numbers, not real prices).
-- Run AFTER db/schema.sql. Ids start at 1 because schema.sql recreates the tables.

-- 4 instruments in 3 currencies (ids 1-4, in this order)
INSERT INTO instruments (symbol, name_i, currency, asset_type) VALUES
  ('AAPL',    'Apple Inc.',           'USD', 'stock'),   -- id 1
  ('0700.HK', 'Tencent Holdings',     'HKD', 'stock'),   -- id 2
  ('SAP.DE',  'SAP SE',               'EUR', 'stock'),   -- id 3
  ('SPY',     'SPDR S&P 500 ETF',     'USD', 'etf');     -- id 4 (also our benchmark)

-- 7 trades in December 2026
INSERT INTO transactions (instrument_id, trade_date, side, quantity, price, fee) VALUES
  (1, '2026-12-01', 'BUY',  10,  230.00, 1),
  (2, '2026-12-02', 'BUY',  100, 420.00, 20),
  (4, '2026-12-03', 'BUY',  5,   600.00, 1),
  (1, '2026-12-07', 'BUY',  5,   235.00, 1),
  (3, '2026-12-08', 'BUY',  8,   210.00, 2),
  (1, '2026-12-10', 'SELL', 6,   240.00, 1),
  (2, '2026-12-11', 'SELL', 40,  430.00, 15);

-- Daily closes, trading days 1-11 Dec (no weekend 5-6 Dec).
-- SAP.DE has NO price on 2026-12-09 on purpose: a "missing day" for the Day 5 quality checks.
INSERT INTO prices (instrument_id, price_date, close_i, source) VALUES
  (1, '2026-12-01', 231.00, 'demo'), (1, '2026-12-02', 229.50, 'demo'), (1, '2026-12-03', 232.10, 'demo'),
  (1, '2026-12-04', 233.40, 'demo'), (1, '2026-12-07', 235.20, 'demo'), (1, '2026-12-08', 236.00, 'demo'),
  (1, '2026-12-09', 238.30, 'demo'), (1, '2026-12-10', 240.10, 'demo'), (1, '2026-12-11', 239.00, 'demo'),
  (2, '2026-12-01', 418.00, 'demo'), (2, '2026-12-02', 421.00, 'demo'), (2, '2026-12-03', 425.40, 'demo'),
  (2, '2026-12-04', 423.00, 'demo'), (2, '2026-12-07', 426.80, 'demo'), (2, '2026-12-08', 428.20, 'demo'),
  (2, '2026-12-09', 427.00, 'demo'), (2, '2026-12-10', 429.60, 'demo'), (2, '2026-12-11', 431.00, 'demo'),
  (3, '2026-12-01', 205.00, 'demo'), (3, '2026-12-02', 206.40, 'demo'), (3, '2026-12-03', 207.10, 'demo'),
  (3, '2026-12-04', 208.00, 'demo'), (3, '2026-12-07', 209.50, 'demo'), (3, '2026-12-08', 210.20, 'demo'),
                                     (3, '2026-12-10', 212.00, 'demo'), (3, '2026-12-11', 211.30, 'demo'),
  (4, '2026-12-01', 598.00, 'demo'), (4, '2026-12-02', 599.20, 'demo'), (4, '2026-12-03', 601.00, 'demo'),
  (4, '2026-12-04', 603.50, 'demo'), (4, '2026-12-07', 602.10, 'demo'), (4, '2026-12-08', 605.00, 'demo'),
  (4, '2026-12-09', 606.40, 'demo'), (4, '2026-12-10', 608.00, 'demo'), (4, '2026-12-11', 607.20, 'demo');

-- FX: 1 EUR = rate in quote currency (the same shape the Frankfurter API returns)
INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate) VALUES
  ('2026-12-01', 'EUR', 'USD', 1.0500), ('2026-12-01', 'EUR', 'HKD', 8.1700),
  ('2026-12-02', 'EUR', 'USD', 1.0520), ('2026-12-02', 'EUR', 'HKD', 8.1850),
  ('2026-12-03', 'EUR', 'USD', 1.0480), ('2026-12-03', 'EUR', 'HKD', 8.1540),
  ('2026-12-04', 'EUR', 'USD', 1.0510), ('2026-12-04', 'EUR', 'HKD', 8.1780),
  ('2026-12-07', 'EUR', 'USD', 1.0550), ('2026-12-07', 'EUR', 'HKD', 8.2090),
  ('2026-12-08', 'EUR', 'USD', 1.0570), ('2026-12-08', 'EUR', 'HKD', 8.2240),
  ('2026-12-09', 'EUR', 'USD', 1.0530), ('2026-12-09', 'EUR', 'HKD', 8.1930),
  ('2026-12-10', 'EUR', 'USD', 1.0490), ('2026-12-10', 'EUR', 'HKD', 8.1620),
  ('2026-12-11', 'EUR', 'USD', 1.0500), ('2026-12-11', 'EUR', 'HKD', 8.1700);

-- One finished pipeline run (35 prices + 18 FX rates = 53 rows)
INSERT INTO pipeline_runs (started_at, finished_at, status_i, rows_loaded) VALUES
  ('2026-12-11 22:00:00+08', '2026-12-11 22:01:30+08', 'success', 53);
