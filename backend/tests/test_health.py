from fastapi.testclient import TestClient

from app.main import app


# Verify that the health endpoint returns the expected status and JSON.
def test_health():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}