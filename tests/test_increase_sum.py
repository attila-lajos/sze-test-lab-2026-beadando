import json
from pathlib import Path
import sys
import pytest
from pytest_bdd import given, parsers, scenario, then, when

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import create_app

FEATURE_PATH = Path(__file__).resolve().parent / "features" / "increase_sum.feature"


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


def _parse_value(raw: str):
    """Parse integer, float, or quoted/unquoted string literal from Gherkin."""
    cleaned = raw.strip()
    if (cleaned.startswith("'") and cleaned.endswith("'")) or (
        cleaned.startswith('"') and cleaned.endswith('"')
    ):
        return cleaned[1:-1]
    try:
        return int(cleaned)
    except ValueError:
        try:
            return float(cleaned)
        except ValueError:
            return cleaned


@scenario(str(FEATURE_PATH), "Successfully add a positive number")
def test_add_positive():
    pass


@scenario(str(FEATURE_PATH), "Successfully add a negative number")
def test_add_negative():
    pass


@scenario(str(FEATURE_PATH), "Attempt to add a non number")
def test_add_non_number():
    pass


@given(parsers.parse("the API has a cumulative sum of {initial_sum}"))
def given_cumulative_sum(context, client, initial_sum):
    value = _parse_value(initial_sum)
    context["app"].config["CUMULATIVE_SUM"] = value


@when(
    parsers.parse(
        "the user sends a POST request with the value of {value} to add to the cumulative sum"
    )
)
def when_send_post_add(context, client, value):
    parsed_value = _parse_value(value)
    response = client.post(
        "/sum/add",
        data=json.dumps({"value": parsed_value}),
        content_type="application/json",
    )
    context["response"] = response


@then(parsers.parse("the response status code should be {status_code:d}"))
def then_status_code(context, status_code):
    assert context["response"].status_code == status_code


@then(parsers.parse("the response should contain the updated cumulative sum: {expected_sum}"))
def then_updated_sum(context, expected_sum):
    payload = context["response"].get_json()
    assert payload is not None
    assert payload.get("cumulative_sum") == _parse_value(expected_sum)


@then(parsers.parse('the response should contain a "{expected_message}" error message'))
def then_error_message(context, expected_message):
    payload = context["response"].get_json()
    assert payload is not None
    error_text = str(payload.get("error", "")).lower()
    assert expected_message.lower() in error_text


@then(parsers.parse("the cumulative sum should be unchanged: {expected_sum}"))
def then_sum_unchanged(context, client, expected_sum):
    expected = _parse_value(expected_sum)
    assert context["app"].config["CUMULATIVE_SUM"] == expected
    sum_response = client.get("/sum").get_json()
    assert sum_response.get("cumulative_sum") == expected