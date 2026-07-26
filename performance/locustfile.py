from locust import HttpUser, between, task
import time
from config import NOTES_API_URL

class NotesApiUser(HttpUser):
    wait_time = between(1, 3)
    host = NOTES_API_URL

    def on_start(self):
        unique_email = f"locust_test{int(time.time()*1000)}@gmail.com" # *1000 gives millisecond precision to differ simulated users from eachother
        register_payload = {
        "name" : "locust_user",
        "email" : unique_email,
        "password" : "locust_12334"
        }
        register_response = self.client.post("/users/register", json=register_payload)
        login_payload = {
        "email" : unique_email,
        "password" : "locust_12334"
        }
        login_response = self.client.post("/users/login", json=login_payload)
        self.token = login_response.json()["data"]["token"]

    @task
    def get_all_notes(self):
        self.client.get("/notes", headers={"X-AUTH-TOKEN": self.token})

    @task
    def get_profile(self):
        self.client.get("/users/profile", headers={"X-AUTH-TOKEN": self.token})