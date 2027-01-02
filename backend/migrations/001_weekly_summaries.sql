CREATE TABLE weekly_summaries (id SERIAL PRIMARY KEY,
                               week_end DATE NOT NULL,
                               base_currency TEXT NOT NULL CHECK (base_currency ~ '^[A-Z]{3}$'),
                               summary_text TEXT NOT NULL,
                               created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                               UNIQUE (week_end, base_currency));