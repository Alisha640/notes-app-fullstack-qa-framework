# BDD_Automation

## Advanced QA Engineering Automation Framework

An end-to-end QA automation framework covering UI, API, database, contract and performance testing for a Notes web application. Built with pytest, pytest-bdd and Selenium, supporting both Chrome and Firefox.

---

## Core Technical Highlights

- **Behavior-Driven Development (BDD)**
  - Uses `pytest-bdd` with Gherkin feature files in `features/`.
  - Step definitions in `steps/` connect business-readable scenarios to automation logic.
- **Full-stack state chaining**
  - Creates test data through the Notes API and validates downstream behavior across the stack.
  - API chaining includes registration, login, note creation, note update, retrieval, and cleanup.
- **Database verification**
  - Validates persistence with SQLite3 in `tests/test_db_validation.py`.
  - Uses `conftest.py` database fixture and direct SQL assertions to verify inserts, updates and deletes.
- **Advanced Shadow DOM automation**
  - Uses explicit Shadow DOM root access in `pages/shadow_dom_page.py`.
  - Supports deep DOM interaction through script execution for hidden UI controls.
- **API contract testing with JSON Schema**
  - Validates API response payloads using `jsonschema` in `tests/test_api_json_schema.py`.
  - Ensures response structure correctness for single note and note list objects.
- **Performance testing with Locust**
  - Includes load test definitions in `performance/locustfile.py`.
  - Uses token-based authentication and simulated user flows for `/notes` and `/users/profile` endpoints.
- **Strong framework architecture**
  - Implements Page Object Model (POM) in `pages/`.
  - Centralized configuration in `conftest.py` for browser launch, retries, fixtures and reporting.
  - Supports secure environment variable management via `.env` and `python-dotenv`.
  - Enables multi-browser testing for Chrome and Firefox.
- **CI/CD integration**
  - GitHub Actions workflow defined in `.github/workflows/test.yml`.
  - Executes headless test runs, installs dependencies and supports secrets for secure credentials.

---

## Repository Structure

- `features/`
  - Gherkin feature files drive the BDD scenarios.
- `steps/`
  - Step implementations that map Gherkin steps to executable automation logic.
- `pages/`
  - Page Object Model classes encapsulate UI behavior and element interactions.
- `tests/`
  - Core automation validations for API contract, database persistence, UI Shadow DOM, and API chaining.
- `performance/`
  - Locust load test definitions and performance simulation code.
- `reports/`
  - Allure test reports and results outputs.
- `config.py`
  - Centralized environment and endpoint configuration.
- `conftest.py`
  - Pytest fixture definitions for browser setup, API request wrapper, database connection, and failure attachments.

---

## Test Execution Metrics & Reporting

### UI & API Functional Automation (Allure Dashboard)
The framework integrates Allure Reporting to map automated execution steps, custom assertions, and logs into a visual layout. Browser actions capture automatic failure screenshots dynamically injected into the step metrics.

![Allure Dashboard](assets/allure-screenshot.png)

### Non-Functional Load Testing (Locust)
A load test was executed against the production endpoints to evaluate stability and performance under concurrent user load. The complete interactive report sheet can be accessed directly at `performance/locust_report.html`.

![Locust Dashboard](assets/locust-screenshot.png)

*   **Simulation Scale:** Scaled and stabilized at a peak load of 15 concurrent users ramping up over the initial test window.
*   **Throughput Metrics:** Achieved a steady processing velocity fluctuating reliably between 6 to 7 Requests Per Second (RPS).
*   **System Integrity:** 0 failures detected; the flat error metric registers a perfect 100% processing success rate across the operational duration.

---

## Local Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd BDD_Automation
```

2. Create a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add a `.env` file with your secure credentials:

```env
NOTES_USER_EMAIL=<your-email>
NOTES_USER_PASSWORD=<your-password>
NOTES_API_PASSWORD=<api-password>
```

---

## Running Tests

### BDD and UI Tests

```bash
pytest steps/ tests/ --headless --alluredir=reports/allure-results
```

### Multi-browser execution

```bash
pytest steps/ tests/ --browser firefox --headless --alluredir=reports/allure-results
```

### API Contract Validation

```bash
pytest tests/test_api_json_schema.py --alluredir=reports/allure-results
```

### Database Verification

```bash
pytest tests/test_db_validation.py --alluredir=reports/allure-results
```

### Shadow DOM UI Automation

```bash
pytest tests/test_ui_shadow_dom.py --browser chrome --alluredir=reports/allure-results
```

### Performance Testing

```bash
locust -f performance/locustfile.py --host=https://practice.expandtesting.com/notes/api
```

---

## Reporting

- Allure reports are generated under `reports/allure-results/`.
- Use Allure CLI to serve the dashboard locally after a test run.
- Performance reports can be generated from the Locust execution environment.

---

## CI/CD

- GitHub Actions pipeline configured in `.github/workflows/test.yml`.
- The workflow installs Python, browsers, dependencies, and runs headless tests.
- Secure secrets for credentials are injected through GitHub Actions secrets.

---

## Notes

- Ensure `.env` is never committed to source control.
- Confirm browser drivers are installed or use `webdriver-manager` if required.
- Test data creation is isolated per run, and cleanup logic exists to prevent cross-test pollution.
