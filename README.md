# Notes App — Full-Stack QA Automation Framework

A QA automation framework covering UI, API, database, and load testing for a Notes web application, built with pytest, pytest-bdd, and Selenium (Chrome and Firefox).

This project practices testing a full application stack together — not just the UI in isolation — including API-driven test data setup, database-level verification, and a basic introduction to load testing with Locust.

## What's covered

- **BDD** — Gherkin feature files (`features/`) mapped to step definitions (`steps/`) via `pytest-bdd`
- **Full-stack state chaining** — registration, login, note creation, update, retrieval, and cleanup, driven through the Notes API
- **Database verification** — SQLite assertions confirming inserts/updates/deletes actually persisted, not just that the API returned success
- **API contract testing** — response shape validation using `jsonschema` for single-note and note-list responses
- **Shadow DOM automation** — direct Shadow DOM root access for UI elements not reachable through standard locators
- **Basic load testing** — a Locust script simulating a small number of concurrent users against the practice API, as an introduction to load-testing concepts rather than a full performance test suite
- **Cross-browser execution** — Chrome and Firefox
- **Reporting** — Allure, with automatic failure screenshots
- **CI/CD** — GitHub Actions running headless tests on push/PR, with credentials handled via repo secrets

## Load test — honest numbers

A Locust script was run against the practice API (`practice.expandtesting.com`) to get hands-on experience with load-testing tooling, not to represent a real production load scenario:

- Simulated 15 concurrent users
- Observed ~6–7 requests/second
- 0 failures during the run

This is a small-scale exercise, intended as a first pass at load testing concepts — not a substitute for a proper performance test suite against realistic traffic volumes.

![Allure Dashboard](assets/allure-screenshot.png)
![Locust Dashboard](assets/locust-screenshot.png)

## Tech stack

- **Automation:** Selenium, pytest
- **BDD:** `pytest-bdd`
- **Database:** `sqlite3`
- **API contract testing:** `jsonschema`
- **Load testing:** Locust
- **Reporting:** `allure-pytest`
- **CI:** GitHub Actions

## Project structure
├── features/ # Gherkin feature files
├── steps/ # Step definitions
├── pages/ # Page Object Model
├── tests/ # API contract, DB, Shadow DOM, chaining tests
├── performance/ # Locust load test script
├── reports/ # Allure results
├── config.py
└── conftest.py # fixtures: browser setup, API wrapper, DB connection, failure screenshots


## Setup

```bash
git clone https://github.com/Alisha640/notes-app-fullstack-qa-framework.git
cd notes-app-fullstack-qa-framework

python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
NOTES_USER_EMAIL=<your-email>
NOTES_USER_PASSWORD=<your-password>
NOTES_API_PASSWORD=<api-password>
```

## Running tests

```bash
# BDD + UI
pytest steps/ tests/ --headless --alluredir=reports/allure-results

# Cross-browser
pytest steps/ tests/ --browser firefox --headless --alluredir=reports/allure-results

# API contract validation
pytest tests/test_api_json_schema.py --alluredir=reports/allure-results

# Database verification
pytest tests/test_db_validation.py --alluredir=reports/allure-results

# Shadow DOM
pytest tests/test_ui_shadow_dom.py --browser chrome --alluredir=reports/allure-results

# Load test
locust -f performance/locustfile.py --host=https://practice.expandtesting.com/notes/api
```

## CI/CD

GitHub Actions runs the headless suite on every push/PR, installing dependencies and browsers, with credentials injected via repository secrets.

## Notes

This is a learning project built as part of a structured QA automation roadmap. Test data is created and cleaned up per run to avoid cross-test pollution. `.env` is gitignored and never committed.