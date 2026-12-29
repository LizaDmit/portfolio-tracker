from pipeline.load import start_run
from pipeline.quality_checks import run_all_checks


def count_missing(conn):
    return conn.execute(
        "SELECT COUNT(*) FROM quality_issues WHERE check_name = 'missing_day'"
    ).fetchone()[0]


def test_missing_day_is_flagged(portfolio):
    run_id = start_run()
    run_all_checks(run_id, "2026-12-08", "2026-12-09")
    assert count_missing(portfolio) == 2


def test_checks_are_idempotent(portfolio):
    run_id = start_run()
    run_all_checks(run_id, "2026-12-08", "2026-12-09")
    run_all_checks(run_id, "2026-12-08", "2026-12-09")
    assert count_missing(portfolio) == 2