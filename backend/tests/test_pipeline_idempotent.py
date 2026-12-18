import os
import psycopg
from pipeline.run import main

def count(sql):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchone()[0]

def test_rerun_changes_nothing():
    main("2026-12-07", "2026-12-12")
    prices_before = count("SELECT COUNT(*) FROM prices")
    fx_before = count("SELECT COUNT(*) FROM fx_rates")

    main("2026-12-07", "2026-12-12")

    assert prices_before == count("SELECT COUNT(*) FROM prices")
    assert fx_before == count("SELECT COUNT(*) FROM fx_rates")