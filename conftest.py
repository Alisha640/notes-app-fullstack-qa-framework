import pytest
import os
import allure
import requests
import sqlite3
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

def pytest_addoption(parser):
    parser.addoption('--browser', default='chrome', help='Browser: chrome or firefox')
    parser.addoption('--headless', action='store_true', help='Run headless')

@pytest.fixture
def api_request():
    def _request(method, url, **kwargs):
        try:
            response = requests.request(method, url, timeout=10, **kwargs)
            return response
        # requests.exceptions.RequestException is the base class for basically all of requests' errors — timeouts, connection errors (server down, DNS failure, no internet), too-many-redirects, SSL errors, etc.
        except requests.exceptions.RequestException as exc:
            pytest.skip(f"API endpoint unavailable: {exc}")
            # halts that test and marks it as SKIPPED in the test report, with your message attached as the skip reason.
    return _request


@pytest.fixture
def driver(request):
    browser = request.config.getoption('--browser')
    headless = request.config.getoption('--headless')
    if browser == 'chrome':
        options = ChromeOptions()
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2
        })
        options.add_argument("--incognito")
        options.add_argument("--disable-notifications")
        #forcing browser to render 1:1 pixel ratio regardless of OS scaling to avoid off landing of elements or entirely missing them
        options.add_argument("--force-device-scale-factor=1")
        options.add_argument("--high-dpi-support=1")
        options.add_argument("--start-maximized")
        if headless:
            options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    elif browser == 'firefox':
        options = FirefoxOptions()
        if headless:
            #setting viewport size explicitly for headless mode to avoid issues with elements not being interactable due to small viewport
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
        if not headless:
            driver.maximize_window()
    else:
         raise ValueError(f"Unsupported browser: {browser}. Choose 'chrome' or 'firefox'.")
         
    yield driver
    driver.quit()

@pytest.fixture(autouse=True)
def attach_screenshot_on_failure(request):
    yield
    driver = request.node.funcargs.get("driver")
    if driver and request.node.rep_call.failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture
def db_connection():
    conn = sqlite3.connect('test_data/notes.db')
    conn.execute("DELETE FROM notes") #cleaning up the table so that rows from previous runs dont collide with new inserts
    # helps avoid; sqlite3.IntegrityError
    yield conn #test runs here
    conn.close()

