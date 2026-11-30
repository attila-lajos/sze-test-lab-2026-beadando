import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import app as app_module  # noqa: E402


@pytest.fixture
def client():
    flask_app = app_module.app
    flask_app.config["TESTING"] = True

    # Reset in-memory cumulative sum if present between tests
    if hasattr(app_module, "reset_sum"):
        app_module.reset_sum()
    elif hasattr(app_module, "cumulative_sum"):
        app_module.cumulative_sum = 0

    with flask_app.test_client() as test_client:
        yield test_client


def test_get_initial_sum(client):
    response = client.get("/sum")

    assert response.status_code == 200
    data = response.get_json()
    assert data is not None
    assert data["sum"] == 0


def test_post_add_updates_cumulative_sum(client):
    first = client.post("/sum/add", json={"amount": 10})
    assert first.status_code in (200, 201)
    assert first.get_json()["sum"] == 10

    second = client.post("/sum/add", json={"amount": 5.5})
    assert second.status_code in (200, 201)
    assert second.get_json()["sum"] == 15.5

    get_resp = client.get("/sum")
    assert get_resp.status_code == 200
    assert get_resp.get_json()["sum"] == 15.5


def test_post_add_negative_and_zero(client):
    client.post("/sum/add", json={"amount": 20})
    resp = client.post("/sum/add", json={"amount": -7})

    assert resp.status_code in (200, 201)
    assert resp.get_json()["sum"] == 13

    zero_resp = client.post("/sum/add", json={"amount": 0})
    assert zero_resp.status_code in (200, 201)
    assert zero_resp.get_json()["sum"] == 13


@pytest.mark.parametrize("payload", [
    {},
    {"wrong_key": 10},
    {"amount": "ten"},
    {"amount": None},
    {"amount": True},
    {"amount": [10]},
])
def test_post_add_invalid_input_returns_client_error(client, payload):
    response = client.post("/sum/add", json=payload)

    assert response.status_code in (400, 422)


def test_post_add_malformed_json_returns_client_error(client):
    response = client.post(
        "/sum/add",
        data="{invalid json",
        content_type="application/json",
    )

    assert response.status_code in (400, 415, 422)