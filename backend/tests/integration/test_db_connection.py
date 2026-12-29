import os
import psycopg

def test_database_is_reachable(db):
    row = db.execute("SELECT 1").fetchone()
    assert row == (1,)