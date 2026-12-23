import os
import sys

sys.path.insert(0, os.path.abspath("app"))

from app import app, facilities


def test_health():
    app.testing = True
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_facility_data():
    assert len(facilities) == 3

    assert facilities[0]["name"] == "Coimbatore Solar Park"
    assert facilities[1]["name"] == "Madurai Solar Park"
    assert facilities[2]["name"] == "Tirunelveli Solar Park"


def test_total_generation():
    total = sum(
        facility["generation"] for facility in facilities
    )

    assert total == 690


def test_failure_detection(monkeypatch):
    app.testing = True
    client = app.test_client()

    monkeypatch.setenv("SIMULATE_FAILURE", "true")

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json["status"] == "unhealthy"
