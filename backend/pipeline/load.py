import os
import psycopg
from pipeline.fetch_fx import fetch_fx
from pipeline.fetch_prices import fetch_prices

def load_fx(rows):
    sql = """
        INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (rate_date, base_currency, quote_currency) DO UPDATE SET rate = EXCLUDED.rate
    """
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.executemany(sql, rows)

def load_prices(rows):
    sql = """
        INSERT INTO prices (instrument_id, price_date, close_i, source)
        SELECT id, %s, %s, 'yfinance' FROM instruments WHERE symbol = %s
        ON CONFLICT (instrument_id, price_date) DO UPDATE SET close_i = EXCLUDED.close_i, source = EXCLUDED.source
    """
    rows_in_order = [(day, close, symbol) for symbol, day, close in rows]
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.executemany(sql, rows_in_order)

def start_run():
    sql = "INSERT INTO pipeline_runs (status_i) VALUES ('running') RETURNING id"
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchone()[0]      

def finish_run(run_id, status, rows_loaded, error_message):
    sql = """
        UPDATE pipeline_runs
        SET finished_at = now(), status_i = %s, rows_loaded = %s, error_message = %s
        WHERE id = %s
    """
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (status, rows_loaded, error_message, run_id))

def get_symbols():
    sql = "SELECT symbol FROM instruments ORDER BY id"
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return [row[0] for row in cur.fetchall()]

def main():
    load_fx(fetch_fx("2026-12-10"))
    load_prices(fetch_prices("AAPL", "2026-12-07", "2026-12-12"))

if __name__ == "__main__":
    main()