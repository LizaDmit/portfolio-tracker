import os
import psycopg
from pipeline.quality_checks import run_all_checks, check_missing_days


def query_one(sql):
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        return conn.execute(sql).fetchone()[0]


def test_missing_day_is_flagged():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        conn.execute("""DELETE FROM prices
                        WHERE instrument_id = (SELECT id FROM instruments WHERE symbol = 'SAP.DE')
                        AND price_date = '2026-12-09'""")
    check_missing_days(1, "2026-12-01", "2026-12-11")
    found = query_one("""SELECT COUNT(*) FROM quality_issues WHERE instrument_id = (SELECT id FROM instruments WHERE symbol = 'SAP.DE')
                        AND issue_date = '2026-12-09'""")
    assert found == 1


def test_checks_are_idempotent():
    run_all_checks(1, "2026-12-01", "2026-12-11")
    before = query_one("""SELECT COUNT(*) FROM quality_issues""")
    run_all_checks(1, "2026-12-01", "2026-12-11")
    after = query_one("""SELECT COUNT(*) FROM quality_issues""")
    assert before == after