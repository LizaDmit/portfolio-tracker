def test_test_db_starts_empty(db):
    count = db.execute("SELECT COUNT(*) FROM prices").fetchone()[0]
    assert count == 0

def test_first_instrument_gets_id_1(db):
    new_id = db.execute(
        "INSERT INTO instruments (symbol, name_i, currency, asset_type) "
        "VALUES (%s, %s, %s, %s) RETURNING id",
        ("TEST", "Test Corp", "USD", "stock"),
    ).fetchone()[0]
    assert new_id == 1