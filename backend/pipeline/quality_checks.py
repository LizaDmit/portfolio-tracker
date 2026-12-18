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

def check_big_jumps(run_id):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute(BIG_JUMPS_SQL, (run_id,)) 
            print(f"big_jump: {cur.rowcount} issues saved")

if __name__ == "__main__":
    check_big_jumps(1)