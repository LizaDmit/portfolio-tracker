import os
import psycopg
from pipeline.run import main


def fake_prices(symbol, start, end):
    return [(symbol, "2026-12-08", 100.0), (symbol, "2026-12-09", 101.0)]


def fake_fx(day):
    return [(day, "EUR", "USD", 1.05), (day, "EUR", "HKD", 8.20)]


def count(conn, sql):
    return conn.execute(sql).fetchone()[0]


def test_rerun_changes_nothing(portfolio, monkeypatch):
    monkeypatch.setattr("pipeline.run.fetch_prices", fake_prices)
    monkeypatch.setattr("pipeline.run.fetch_fx", fake_fx)

    main("2026-12-08", "2026-12-10")
    assert count(portfolio, "SELECT COUNT(*) FROM prices") == 4
    assert count(portfolio, "SELECT COUNT(*) FROM fx_rates") == 4

    main("2026-12-08", "2026-12-10")
    assert count(portfolio, "SELECT COUNT(*) FROM prices") == 4
    assert count(portfolio, "SELECT COUNT(*) FROM fx_rates") == 4