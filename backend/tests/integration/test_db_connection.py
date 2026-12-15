import os
import psycopg

def test_database_is_reachable():
    url = os.environ["DATABASE_URL"]

    with psycopg.connect(url) as conn:
        row = conn.execute("SELECT 1").fetchone()
        
    assert row == (1,)