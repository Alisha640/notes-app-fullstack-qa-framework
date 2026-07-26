import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from pages.login_page import LoginPage
from pages.notes_page import NotesPage
from pytest_bdd import scenarios, given, when, then, parsers
from config import NOTES_USER_EMAIL, NOTES_USER_PASSWORD, NOTES_APP_LOGIN_URL

scenarios('notes_crud.feature')

@given('I am on the notes app page')
def go_to_notes_app_page(driver):
    driver.get(NOTES_APP_LOGIN_URL)
    login_page = LoginPage(driver)
    notes_page = NotesPage(driver)
    login_page.enter_credentials(NOTES_USER_EMAIL, NOTES_USER_PASSWORD)
    login_page.click_login()
    assert notes_page.verify_page_navigation()
    notes_page.clear_previous_notes()

@given(parsers.parse('I create a note titled "{title}"'))
def create_titled_note(driver, title):
    notes_page = NotesPage(driver)
    notes_page.click_add_note_btn()
    notes_page.enter_note_form_title(title)
    notes_page.enter_note_form_description("random")
    notes_page.click_save_note_btn()

@given(parsers.parse('I create two notes titled "{title_1}" and "{title_2}"'))
def create_two_titled_notes(driver, title_1, title_2 ):
    notes_page = NotesPage(driver)
    notes_page.click_add_note_btn()
    notes_page.enter_note_form_title(title_1)
    notes_page.enter_note_form_description("This is title one")
    notes_page.click_save_note_btn()
    notes_page.click_add_note_btn()
    notes_page.enter_note_form_title(title_2)
    notes_page.enter_note_form_description("This is title two")
    notes_page.click_save_note_btn()

@when('I create the following notes:')
# pytest-bdd reads the whole step data table (in features file) nd hands it to step function as datatable which is a list of lists where each inner list is one row of the table
def create_notes(driver, datatable):
    notes_page = NotesPage(driver)
    headers = datatable[0]  #targeting first list(headers)
    rows = datatable[1:] #slicing lists from list#1-end(values)
    notes_to_create = [dict(zip(headers,row)) for row in rows] #zip takes two lists and pairs them up position by position
    for row in notes_to_create:
        category = row['category']
        title = row['title']
        description = row['description']
        notes_page.click_add_note_btn()
        notes_page.select_note_form_category(category)
        notes_page.enter_note_form_title(title)
        notes_page.enter_note_form_description(description)
        notes_page.click_save_note_btn()

@when('I click the checkbox of the created note')
def mark_note_completed(driver):
    notes_page = NotesPage(driver)
    notes_page.mark_note_complete()

@when('I delete the created note')
def delete_created_note(driver):
    notes_page = NotesPage(driver)
    notes_page.click_delete_note_btn()
    notes_page.click_delete_note_confirmation_btn()
    notes_page.delete_modal_gone()

@when(parsers.parse('I search for "{title_name}"'))
def search_for_note(driver, title_name):
    notes_page = NotesPage(driver)
    notes_page.search_for_note(title_name)
    notes_page.hit_search_btn()

@allure.title("Notes Count Validation after creating 3 notes")
@allure.severity(allure.severity_level.NORMAL)
@then('I should see all 3 notes on the page')
def verify_notes_count(driver):
    notes_page = NotesPage(driver)
    assert notes_page.get_notes_count() == 3

@allure.title("Validation of Note Completion")
@allure.severity(allure.severity_level.NORMAL)
@then('I should see the note marked as completed')
def verify_note_marked_completed(driver):
    notes_page = NotesPage(driver)
    assert notes_page.note_completion_verification() == True

@allure.title("Validation of Note Deletion")
@allure.severity(allure.severity_level.CRITICAL)
@then('I should not see the created note on the page')
def verify_note_deletion(driver):
    notes_page = NotesPage(driver)
    assert notes_page.get_notes_count() == 0

@allure.title("Search Result Validation")
@allure.severity(allure.severity_level.CRITICAL)
@then(parsers.parse('I should see "{title_name}"'))
def verify_search_results_for_first_title(driver, title_name):
    notes_page = NotesPage(driver)
    assert notes_page.get_note_title() == title_name

@allure.title("Search Result Validation")
@allure.severity(allure.severity_level.NORMAL)
@then(parsers.parse('I should not see "{title_name}"'))
def verify_search_results_for_second_title(driver, title_name):
    notes_page = NotesPage(driver)
    assert notes_page.get_note_title() != title_name