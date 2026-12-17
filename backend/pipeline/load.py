import os
import psycopg
from pipeline.fetch_fx import fetch_fx

def load_fx(rows):
    sql = """
        INSERT INTO fx_rates (rate_date, base_currency, quote_currency, rate)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (rate_date, base_currency, quote_currency) DO UPDATE SET rate = EXCLUDED.rate
    """
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.executemany(sql, rows)

def main():
    load_fx(fetch_fx("2026-12-10"))

if __name__ == "__main__":
    main()