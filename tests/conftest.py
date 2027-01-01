import csv
import json
import os
from datetime import datetime

import pytest
import pytest_html

from config.config import Config
from core.driver_factory import create_driver
from core.logger import get_logger
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=Config.DEFAULT_BROWSER,
        help="Browser to run tests on: chrome or firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=Config.HEADLESS,
        help="Run browser in headless mode",
    )


@pytest.fixture(scope="session")
def test_data():
    data_path = os.path.join("data", "test_data.json")
    with open(data_path, encoding="utf-8") as f:
        return json.load(f)


def load_invalid_logins():
    csv_path = os.path.join("data", "invalid_logins.csv")
    with open(csv_path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    logger = get_logger("fixture")
    logger.info(f"Starting {browser} (headless={headless}) for {request.node.name}")
    drv = create_driver(browser=browser, headless=headless)
    yield drv
    logger.info(f"Quitting {browser} for {request.node.name}")
    drv.quit()


@pytest.fixture
def home_page(driver):
    return HomePage(driver)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def product_page(driver):
    return ProductPage(driver)


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def logged_in_user(login_page, test_data):
    creds = test_data["valid_user"]
    login_page.load().login(creds["email"], creds["password"])
    assert login_page.is_logged_in(), "Expected user to be logged in."
    return login_page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            os.makedirs(os.path.join("reports", "screenshots"), exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = item.name.replace("/", "_").replace("[", "_").replace("]", "_")
            screenshot_path = os.path.join(
                "reports", "screenshots", f"{safe_name}_{timestamp}.png"
            )
            drv.save_screenshot(screenshot_path)
            extra.append(pytest_html.extras.image(screenshot_path))
            report.extras = extra
