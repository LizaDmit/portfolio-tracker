import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db import get_conn

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_summary_bad_date():
    response = client.get("/summary?day=banana")
    assert response.status_code == 422

def test_summary_no_prices(db):
    app.dependency_overrides[get_conn] = lambda: db
    response = client.get("/summary?day=2026-12-06")
    app.dependency_overrides.clear()
    assert response.status_code == 404
    assert response.json() == {"detail": "No prices for this day"}

def test_summary_hkd(portfolio):
    app.dependency_overrides[get_conn] = lambda: portfolio
    response = client.get("/summary?day=2026-12-08&base=HKD")
    app.dependency_overrides.clear()
    assert response.status_code == 200
    assert response.json()["value"] == pytest.approx(32191.48, abs=0.01)