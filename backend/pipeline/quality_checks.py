import os
import psycopg

BIG_JUMPS_SQL = """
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
INSERT INTO quality_issues (run_id, instrument_id, issue_date, check_name, details)
SELECT %s, instrument_id, price_date, 'big_jump',
       'moved ' || ROUND(change * 100, 1) || ' pct vs previous close'
FROM changes
WHERE ABS(change) > 0.25
ON CONFLICT (instrument_id, issue_date, check_name) DO NOTHING;
"""

MISSING_DAYS_SQL = """
WITH days AS (
  SELECT d::date AS day
  FROM generate_series(%s::date, %s::date, interval '1 day') AS d
  WHERE EXTRACT(ISODOW FROM d) BETWEEN 1 AND 5
),
grid AS (
  SELECT i.id AS instrument_id, i.symbol, days.day
  FROM instruments i
  CROSS JOIN days
)
INSERT INTO quality_issues (run_id, instrument_id, issue_date, check_name, details)
SELECT %s, g.instrument_id, g.day, 'missing_day', 'day missed: ' || g.day   -- FIXED
FROM grid g
LEFT JOIN prices p
  ON g.instrument_id = p.instrument_id AND g.day = p.price_date
WHERE p.instrument_id IS NULL
ON CONFLICT (instrument_id, issue_date, check_name) DO NOTHING;
"""

STALE_PRICES_SQL = """
WITH with_prev AS (
    SELECT instrument_id, price_date, close_i,
        LAG(p.close_i) OVER (PARTITION BY instrument_id ORDER BY p.price_date) AS prev_close
    FROM prices p
)
INSERT INTO quality_issues (run_id, instrument_id, issue_date, check_name, details)
SELECT %s, instrument_id, price_date, 'stale_price',
       'same close as previous day: ' || close_i
FROM with_prev
WHERE close_i = prev_close
ON CONFLICT (instrument_id, issue_date, check_name) DO NOTHING;
"""


def check_big_jumps(run_id):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(BIG_JUMPS_SQL, (run_id,))  # FIXED
            print(f"big_jump: {cur.rowcount} issues saved")


def check_missing_days(run_id, start, end):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(MISSING_DAYS_SQL, (start, end, run_id))
            print(f"missing_day: {cur.rowcount} issues saved")


def check_stale_prices(run_id):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(STALE_PRICES_SQL, (run_id,))  # FIXED
            print(f"stale_price: {cur.rowcount} issues saved")


def run_all_checks(run_id, start, end):
    check_big_jumps(run_id)
    check_missing_days(run_id, start, end)
    check_stale_prices(run_id)


if __name__ == "__main__":
    run_all_checks(1, "2026-12-01", "2026-12-11")