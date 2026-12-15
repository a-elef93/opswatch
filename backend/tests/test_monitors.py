from itertools import count

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.routers import monitors


# Give each test an empty monitor store and a fresh ID counter.
@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(monitors, "monitors", {})
    monkeypatch.setattr(monitors, "monitor_id_counter", count(1))

    with TestClient(app) as test_client:
        yield test_client


# Verify that a new monitor receives an ID and default settings.
def test_create_monitor(client):
    data = {
        "name": "Google",
        "url": "https://google.com/"
    }

    response = client.post("/monitors", json=data)

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        **data,
        "interval": 60,
        "enabled": True,
    }


# Verify that an invalid interval prevents monitor creation.
def test_invalid_interval(client):
    data = {
        "name": "Google",
        "url": "https://google.com/",
        "interval": -10
    }

    response = client.post("/monitors", json=data)

    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "interval"]
    assert client.get("/monitors").json() == []