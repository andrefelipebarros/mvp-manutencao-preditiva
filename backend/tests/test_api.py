"""Testes de integração da API."""
import pytest

from app import app

VALID = {"type": "M", "air_temperature": 298.1, "process_temperature": 308.6,
         "rotational_speed": 1551, "torque": 42.8, "tool_wear": 0}


@pytest.fixture
def client():
    return app.test_client()


def test_predicts_with_valid_input(client):
    response = client.post("/api/predict", json=VALID)
    assert response.status_code == 200
    assert response.get_json()["prediction"] in (0, 1)


@pytest.mark.parametrize("change", [
    {"type": "X"}, {"torque": "alto"}, {"torque": 999},
    {"tool_wear": None}, {"torque": True},
])
def test_rejects_invalid_input(client, change):
    response = client.post("/api/predict", json={**VALID, **change})
    assert response.status_code == 400
