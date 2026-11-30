from pathlib import Path
import sys
import pytest
from pytest_bdd import given, parsers, scenario, then, when

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import create_app

FEATURE_PATH = Path(__file__).resolve().parent / "features" / "retrieve_sum.feature"


@pytest.fixture
def context():
    """Shared state per scenario."""
    return {}


@pytest.fixture
def client(context):
    flask_app = create_app(initial_sum=0)
    flask_app.config["TESTING"] = True
    context["app"] = flask_app
    with flask_app.test_client() as test_client:
        yield test_client


def _parse_number(raw: str):
    cleaned = raw.strip()
    try:
        return int(cleaned)
    except ValueError:
        return float(cleaned)


@scenario(str(FEATURE_PATH), "Successfully retrieve the cumulative sum")
def test_retrieve_cumulative_sum():
    pass


@given(parsers.parse("the API has a cumulative sum of {initial_sum}"))
def given_cumulative_sum(context, client, initial_sum):
    value = _parse_number(initial_sum)
    context["app"].config["CUMULATIVE_SUM"] = value

@when("the user sends a GET request")
def when_send_get_request(context, client):
    context["response"] = client.get("/sum")


@then(parsers.parse("the response status code should be {status_code:d}"))
def then_status_code(context, status_code):
    assert context["response"].status_code == status_code


@then(parsers.parse("the response should contain the cumulative sum: {expected_sum}"))
def then_response_contains_sum(context, expected_sum):
    payload = context["response"].get_json()
    assert payload is not None
    assert payload.get("cumulative_sum") == _parse_number(expected_sum)