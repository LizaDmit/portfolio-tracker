DROP TABLE IF EXISTS weekly_summaries, quality_issues, pipeline_runs, fx_rates, prices, transactions, instruments;

CREATE TABLE instruments (id SERIAL PRIMARY KEY, 
                        symbol TEXT NOT NULL UNIQUE,
                        name_i TEXT NOT NULL,
                        currency TEXT NOT NULL CHECK (length(currency) = 3),
                        asset_type TEXT NOT NULL CHECK (asset_type IN ('stock', 'etf')));

CREATE TABLE transactions (id SERIAL PRIMARY KEY,
                           instrument_id INTEGER NOT NULL REFERENCES instruments(id),
                           trade_date DATE NOT NULL,
                           side TEXT NOT NULL CHECK (side in ('BUY', 'SELL')),
                           quantity NUMERIC(18,6) NOT NULL CHECK (quantity > 0),
                           price NUMERIC(18,6) NOT NULL CHECK (price > 0),
                           fee NUMERIC(18,6) DEFAULT 0 NOT NULL CHECK (fee >= 0));

CREATE TABLE prices (id SERIAL PRIMARY KEY, 
                    instrument_id INTEGER NOT NULL REFERENCES instruments(id),
                    price_date DATE NOT NULL,
                    close_i NUMERIC(18,6) NOT NULL CHECK (close_i > 0),
                    source TEXT NOT NULL,
                    UNIQUE (instrument_id, price_date));

CREATE TABLE fx_rates (id SERIAL PRIMARY KEY,
                        rate_date DATE NOT NULL,
                        base_currency TEXT NOT NULL CHECK (base_currency ~ '^[A-Z]{3}$'),
                        quote_currency TEXT NOT NULL CHECK (quote_currency ~ '^[A-Z]{3}$'),
                        rate NUMERIC(18,6) NOT NULL CHECK (rate > 0),
                        UNIQUE (rate_date, base_currency, quote_currency));

CREATE TABLE pipeline_runs (id SERIAL PRIMARY KEY,
                            started_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                            finished_at TIMESTAMPTZ,
                            status_i TEXT NOT NULL CHECK (status_i in ('running', 'success', 'failed')),
                            rows_loaded INTEGER NOT NULL DEFAULT 0 CHECK (rows_loaded >= 0),
                            error_message TEXT);

CREATE TABLE quality_issues (id SERIAL PRIMARY KEY,
                            run_id INTEGER NOT NULL REFERENCES pipeline_runs(id),
                            instrument_id INTEGER REFERENCES instruments(id),
                            issue_date DATE NOT NULL,
                            check_name TEXT NOT NULL CHECK (check_name in ('missing_day', 'stale_price', 'big_jump', 'fetch_failed')),
                            details TEXT NOT NULL,
                            created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                            resolved_at TIMESTAMPTZ,
                            UNIQUE (instrument_id, issue_date, check_name));

CREATE INDEX idx_transactions_instrument_date ON transactions (instrument_id, trade_date);

CREATE TABLE weekly_summaries (id SERIAL PRIMARY KEY,
                               week_end DATE NOT NULL,
                               base_currency TEXT NOT NULL CHECK (base_currency ~ '^[A-Z]{3}$'),
                               summary_text TEXT NOT NULL,
                               created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                               UNIQUE (week_end, base_currency));




