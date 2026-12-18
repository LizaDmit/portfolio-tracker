def test_test_db_starts_empty(db):
    count = db.execute("SELECT COUNT(*) FROM prices").fetchone()[0]
    assert count == 0