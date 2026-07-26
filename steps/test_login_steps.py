import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from pages.login_page import LoginPage
from pytest_bdd import scenarios, given, when, then, parsers
from config import NOTES_USER_EMAIL, NOTES_USER_PASSWORD, NOTES_APP_LOGIN_URL

# tells pytest-bdd to connect the feature file to this step definition file
scenarios('login.feature')

# lookup python dictionary- replaces if/else conditional statements that make the code repetitive nd messy
CREDENTIAL_MAP = {
    "valid_credentials" : (NOTES_USER_EMAIL, NOTES_USER_PASSWORD),
    "wrong_password" : (NOTES_USER_EMAIL, "12wrong_pass"),
    "unregistered_email" : ("ariavoss34@gmail.com", NOTES_USER_PASSWORD)
}

# step definitions
@given('I am on the login page')
def go_to_login_page(driver):
    driver.get(NOTES_APP_LOGIN_URL)

@when(parsers.parse('I enter credential_type "{credential_type}"'))
def enter_credentials(driver, credential_type):
    login_page = LoginPage(driver)
    # (None, None) is just a safety net, for instance; if a typo exists in feature file, cred map won't be successful nd python will return none(empty-FALSE) instead
    username, password = CREDENTIAL_MAP.get(credential_type, (None, None))
    # not- opposite
    if not username:
        raise ValueError(f"Unknown credential type passed from feature file: {credential_type}")

    login_page.enter_credentials(username, password)
    login_page.click_login()

@allure.title("Login Result Validation")
@allure.severity(allure.severity_level.BLOCKER)
@then(parsers.parse('I should see "{expected_message}"'))
def validate_results(driver, expected_message):
    login_page = LoginPage(driver)
    if expected_message == "Lands on the Notes App":
        assert "notes/app" in driver.current_url
    else:
        assert expected_message == login_page.get_flash_text()


