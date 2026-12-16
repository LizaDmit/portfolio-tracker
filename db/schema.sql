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


