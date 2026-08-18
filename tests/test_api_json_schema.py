import pytest
import time
import requests
import allure
import uuid
from datetime import datetime
from jsonschema import validate
from config import NOTES_API_URL, NOTES_API_PASSWORD, NOTES_API_REGISTER_URL, NOTES_API_LOGIN_URL,NOTES_API_NOTES_URL

SINGLE_NOTE_SCHEMA = {
    "type" : "object",
    "properties" : {
        "id" : {"type" : "string"},
        "title" : {"type" : "string"},
        "description" : {"type" : "string"},
        "completed" : {"type" : "boolean"},
        "category" : {"type" : "string"}
    },
    "required" : ["id", "title", "description"]
}

NOTES_LIST_SCHEMA = {
    "type": "array",
    "items": SINGLE_NOTE_SCHEMA
}

@allure.title("helper function for single note schema validation")
@allure.severity(allure.severity_level.NORMAL)
def test_single_note_schema(api_request):
    unique_email = f"alisha{int(time.time())}@gmail.com"
    register_payload = {
        "name" : "Alisha Khalid",
        "email" : unique_email,
        "password" : NOTES_API_PASSWORD
    }
    register_response = api_request("post", NOTES_API_REGISTER_URL, json=register_payload)
    assert register_response.status_code == 201

    login_payload = {
        "email" : unique_email,
        "password" : NOTES_API_PASSWORD
    }
    login_response = api_request("post", NOTES_API_LOGIN_URL, json=login_payload)
    assert login_response.status_code == 200
    login_data = login_response.json()
    get_token = login_data["data"]["token"]

    notes_payload = {
        "title" : "TEST_NOTE_ONE_FOR_SCHEMA",
        "description" : "testing our first note creation",
        "category" : "Personal"
    }
    notes_header = {"X-AUTH-TOKEN": get_token}
    notes_response = api_request("post", NOTES_API_NOTES_URL, json=notes_payload, headers=notes_header)
    assert notes_response.status_code == 200
    notes_data = notes_response.json()
    validate(instance=notes_data["data"], schema=SINGLE_NOTE_SCHEMA)

@allure.title("helper function to register, login and create a note before validating the schema of single note and notes list")
@allure.severity(allure.severity_level.CRITICAL)
def register_login_create_note(api_request, note_title):
    unique_email = f"alisha{uuid.uuid4().hex[:8]}@gmail.com"
    register_payload = {
        "name" : "Alisha Khalid",
        "email" : unique_email,
        "password" : NOTES_API_PASSWORD
    }
    register_response = api_request("post", NOTES_API_REGISTER_URL, json=register_payload)
    assert register_response.status_code == 201

    login_payload = {
        "email" : unique_email,
        "password" : NOTES_API_PASSWORD
    }
    login_response = api_request("post", NOTES_API_LOGIN_URL, json=login_payload)
    assert login_response.status_code == 200
    login_data = login_response.json()
    get_token = login_data["data"]["token"]

    notes_payload = {
        "title" : note_title,
        "description" : "testing our note creation",
        "category" : "Personal"
    }
    notes_header = {"X-AUTH-TOKEN": get_token}
    note_response = api_request("post", NOTES_API_NOTES_URL, json=notes_payload, headers=notes_header)
    assert note_response.status_code == 200
    note_data = note_response.json()["data"]
    return notes_header, note_data

@allure.title("Validation of Single Note Schema")
@allure.severity(allure.severity_level.NORMAL)
def test_single_note_schema(api_request):
    notes_header, note_data = register_login_create_note(api_request, note_title= "NOTE_FOR_SINGLE_NOTE_SCHEMA")
    validate(instance=note_data, schema=SINGLE_NOTE_SCHEMA)

@allure.title("Validation of Notes List Schema by omitting the returned single note data from helper function")
@allure.severity(allure.severity_level.NORMAL)
def test_note_list_schema(api_request):
    # _ means we won't be using whatever is returned by helper func in this place (as in this case; helper func only returns single note and the test func validates a notes' list schema)
    notes_header, _ = register_login_create_note(api_request, note_title= "NOTE_FOR_NOTES_LIST_SCHEMA")
    notes_list_data = api_request("get", NOTES_API_NOTES_URL, headers=notes_header)
    assert notes_list_data.status_code ==  200
    validate(instance=notes_list_data.json()["data"], schema=NOTES_LIST_SCHEMA)
