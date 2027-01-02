from datetime import date
from pipeline.weekly_summary import save_summary, last_friday


def test_save_twice_keeps_one_row(db):
    save_summary(db, date(2026, 12, 25), "EUR", "first text")
    save_summary(db, date(2026, 12, 25), "EUR", "second text")

    rows = db.execute("SELECT summary_text FROM weekly_summaries").fetchall()
    assert rows == [("second text",)]

def test_last_friday():
    assert last_friday(date(2026, 12, 27)) == date(2026, 12, 25)
    assert last_friday(date(2026, 12, 25)) == date(2026, 12, 25)