# pytest-api-framework

A basic API automation testing framework built with **pytest**, **requests**, **python-dotenv**, and **uv**.

This project demonstrates how to structure an API automation project with separated configuration, API client logic, environment variables, and pytest test cases.

## Project Purpose

The purpose of this project is to practice building a maintainable API automation framework instead of writing all API requests directly inside test cases.

This framework separates responsibilities into different layers:

* `config/`: manages environment settings
* `api/`: handles API request logic
* `tests/`: contains pytest test cases and assertions
* `data/`: reserved for test data or expected results
* `.env.example`: provides required environment variable examples

## Tech Stack

* Python 3.13
* pytest
* requests
* python-dotenv
* uv

## Project Structure

```text
pytest-api-framework/
├── api/
│   ├── __init__.py
│   └── api_client.py
│
├── config/
│   └── settings.py
│
├── data/
│
├── tests/
│   ├── __init__.py
│   └── test_users.py
│
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Framework Design

The test execution flow is:

```text
pytest
↓
tests/test_users.py
↓
api/api_client.py
↓
ReqRes API
↓
API response
↓
pytest assertions
↓
PASSED or FAILED
```

## Responsibility of Each Layer

| Layer               | File / Folder         | Responsibility                              |
| ------------------- | --------------------- | ------------------------------------------- |
| Environment Example | `.env.example`        | Shows required environment variables        |
| Config              | `config/settings.py`  | Loads environment variables                 |
| API Client          | `api/api_client.py`   | Builds URL, headers, and sends API requests |
| Test Case           | `tests/test_users.py` | Calls API client and verifies response      |
| Test Runner         | `pytest`              | Executes test cases and reports results     |

## Environment Variables

Create a local `.env` file in the project root.

```env
BASE_URL=https://reqres.in/api
REQRES_API_KEY=reqres-free-v1
```

An example file is provided as `.env.example`:

```env
BASE_URL=https://reqres.in/api
REQRES_API_KEY=your_api_key_here
```

The `.env` file should not be committed to GitHub because it may contain sensitive information such as API keys or tokens.

## Installation

This project uses `uv` for Python dependency management.

Install Python 3.13:

```bash
uv python install 3.13
```

Pin Python version for this project:

```bash
uv python pin 3.13
```

Install dependencies:

```bash
uv sync
```

## Run Tests

Run all tests:

```bash
uv run pytest -v
```

Expected result:

```text
tests/test_users.py::test_get_single_user PASSED
```

## Test Scenario

This project currently includes one API test case.

### GET Single User

Endpoint:

```http
GET /users/2
```

Request header:

```http
x-api-key: <REQRES_API_KEY>
```

Validation:

* Status code should be `200`
* Response body `data.id` should be `2`
* Response body `data.first_name` should be `Janet`

Example assertions:

```python
assert response.status_code == 200
assert body["data"]["id"] == 2
assert body["data"]["first_name"] == "Janet"
```

## API Automation Concept

This project follows a simple API automation framework concept:

```text
Environment settings
↓
API client
↓
Test case
↓
Assertion
↓
Test result
```

The API client is responsible for sending requests.

The test case is responsible for verifying whether the API response matches the expected result.

## Key Learning Points

This project demonstrates the following QA automation concepts:

* API automation with pytest
* API request encapsulation
* Environment variable management
* API key handling through request headers
* Separation between API logic and test assertions
* Basic framework structure for future expansion

## Future Improvements

Possible next steps:

* Add POST, PUT, and DELETE API test cases
* Separate expected test data into `data/`
* Add pytest fixtures with `conftest.py`
* Add Allure report
* Add logging
* Add CI workflow with GitHub Actions
* Support multiple environments such as Dev, QA, and Stage

## Author

Created as part of a QA automation portfolio project.
