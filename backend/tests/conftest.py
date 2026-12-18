import os
import psycopg
import pytest

@pytest.fixture
def db():
    conn = psycopg.connect(os.environ["TEST_DATABASE_URL"])
    conn.execute(
        "TRUNCATE quality_issues, prices, fx_rates, transactions, "
        "pipeline_runs, instruments RESTART IDENTITY CASCADE"
    )
    conn.commit()
    yield conn
    conn.close()