import pytest
import requests
import allure
import time
import uuid
from datetime import datetime
from config import NOTES_API_PASSWORD, NOTES_API_REGISTER_URL, NOTES_API_LOGIN_URL, NOTES_API_NOTES_URL, NOTES_API_URL

@allure.title("Verify Full CRUD Lifecycle and Dynamic API Token State Chaining")
def test_api_chaining(api_request):
    with allure.step("Register a new user everytime with unique email"):
        unique_email = f"alisha{int(time.time())}{uuid.uuid4().hex[:8]}@gmail.com"
        register_payload = {
            "name" : "Alisha Khalid",
            "email" : unique_email,
            "password" : NOTES_API_PASSWORD
        }
        register_response = api_request("post", NOTES_API_REGISTER_URL, json=register_payload)
        assert register_response.status_code == 201

    with allure.step("Login in with the registered credentials and get the token"):
        login_payload = {
            "email" : unique_email,
            "password" : NOTES_API_PASSWORD
        }
        login_response = api_request("post", NOTES_API_LOGIN_URL, json=login_payload)
        assert login_response.status_code == 200
        login_data = login_response.json()
        get_token = login_data["data"]["token"]

    with allure.step("Create a new note and extract the note id from the response"):
        notes_payload = {
            "title" : "TEST_NOTE_ONE",
            "description" : "testing our first note creation",
            "category" : "Personal"
        }
        notes_header = {"X-AUTH-TOKEN": get_token}
        notes_response = api_request("post", NOTES_API_NOTES_URL, json=notes_payload, headers=notes_header)
        assert notes_response.status_code == 200
        notes_data = notes_response.json()
        get_note_id = notes_data["data"]["id"]

    with allure.step("Update the note using the note id and verify the updated title"):
        updated_note_payload = {
            "id" : get_note_id,
            "title" : "TEST_NOTE_ONE_UPDATED",
            "description" : "testing our first note creation",
            "completed" : False,
            "category" : "Personal"
        }
        updated_note_response = api_request("put", f"{NOTES_API_URL}/notes/{get_note_id}", json=updated_note_payload, headers=notes_header)
        assert updated_note_response.status_code == 200
        updated_note_data = updated_note_response.json()
        assert updated_note_data["data"]["title"] == "TEST_NOTE_ONE_UPDATED"

    with allure.step("Fetch the updated note and verify the title"):
        fetch_note_by_id = api_request("get", f"{NOTES_API_URL}/notes/{get_note_id}", headers=notes_header)
        assert fetch_note_by_id.status_code == 200
        fetched_data = fetch_note_by_id.json()
        assert fetched_data["data"]["title"] == updated_note_payload["title"]

    with allure.step("Delete the note and verify its deletion"):
        delete_note_by_id = api_request("delete", f"{NOTES_API_URL}/notes/{get_note_id}", headers=notes_header)
        assert delete_note_by_id.status_code == 200
        verify_note_deletion = api_request("get", f"{NOTES_API_URL}/notes/{get_note_id}", headers=notes_header)
        assert verify_note_deletion.status_code == 404




