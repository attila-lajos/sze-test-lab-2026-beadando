from pathlib import Path
import pytest
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

# Point to where index.html lives; e.g. Path(__file__).resolve().parent.parent / "index.html" for root
HTML_PATH = Path(__file__).resolve().parent.parent / "index.html"

@pytest.fixture
def mock_cumulative_sum_zero(monkeypatch):
    monkeypatch.setitem(flask_app.config, "CUMULATIVE_SUM", 0)
    return flask_app

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def test_cumulative_sum_present(driver):
    assert HTML_PATH.exists(), f"Missing HTML file: {HTML_PATH}"
    driver.get(HTML_PATH.resolve().as_uri())

    try:
        el = driver.find_element(By.ID, "cumulative-sum")
    except NoSuchElementException:
        pytest.fail("Element with id='cumulative-sum' was not found")

    text = el.text.strip()
    value = (el.get_attribute("value") or "").strip()
    assert bool(text or value), "Element 'cumulative-sum' has no value or text"


def test_submit_btn_sends_value_input(driver):
    assert HTML_PATH.exists(), f"Missing HTML file: {HTML_PATH}"
    driver.get(HTML_PATH.resolve().as_uri())

    try:
        value_input = driver.find_element(By.ID, "value-input")
        submit_btn = driver.find_element(By.ID, "submit-btn")
    except NoSuchElementException as exc:
        pytest.fail(f"Required element not found: {exc}")

    value_input.clear()
    value_input.send_keys("5")
    submit_btn.click()

    assert value_input.get_attribute("value") == "5"
    cumulative_el = driver.find_element(By.ID, "cumulative-sum")
    assert cumulative_el.text.strip() or (cumulative_el.get_attribute("value") or "").strip()