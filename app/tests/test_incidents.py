
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_incident():

    response = client.post(
        "/incidents/",
        json={
            "title": "Database failure",
            "description": "Database connection is failing",
            "service_name": "DATABASE",
            "severity": "high",
            "assigned_to": "Rahul"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["service_name"] == "database"
    assert data["severity"] == "high"


def test_invalid_severity():

    response = client.post(
        "/incidents/",
        json={
            "title": "Payment API failure",
            "description": "Payment service is unavailable",
            "service_name": "payment",
            "severity": "urgent"
        }
    )

    assert response.status_code == 422
