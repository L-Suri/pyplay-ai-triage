# Test Architecture — PyPlay-AI-Triage

## Tech Stack
* **Language:** Python (`.venv` virtual environment)
* **Test Runner:** [Pytest](https://docs.pytest.org) (`pytest.ini`)
* **UI Automation:** [Playwright](https://playwright.dev/python) with Page Object Model (POM)
* **API Client:** `requests.Session` wrapped in `utils/api_client.py`
* **Configuration:** `python-dotenv` with `utils/config.py` and `.env.example`

## Project Layout
* `docs/`: `roadmap-and-progress.md`, `test-architecture.md`
* `pages/`: `base_page.py`, `home_page.py`
* `tests/api/`: `test_payload_parser.py`, `test_posts_api.py`
* `tests/ui/`: `test_home_page.py`
* `utils/`: `api_client.py`, `config.py`
* Root config & docs: `.env.example`, `pytest.ini`, `README.md`

## Design Patterns & Conventions
* **Configuration Management (`utils/config.py`):** Centralizes `API_BASE_URL`, `UI_BASE_URL`, and `REQUEST_TIMEOUT` loaded from environment variables via `python-dotenv` with safe defaults. Never commit real secrets in `.env`.
* **API Client (`utils/api_client.py`):** Encapsulates `requests.Session`, normalizes endpoints against `base_url`, applies consistent timeouts, and checks HTTP status via `response.raise_for_status()`.
* **Page Object Model (`pages/`):** `BasePage` holds shared navigation and title helpers; page classes like `HomePage` encapsulate locators and Playwright web-first `expect(...)` assertions so tests stay readable and resilient.
* **Test Execution:** Run the full suite from the project root with `python -m pytest -v`.

## Jira-Style Tracking Workflow on GitHub
* **Tickets / Tasks:** Track milestones, test tasks, and bug fixes in [GitHub Issues](https://github.com/L-Suri/pyplay-ai-triage/issues) labeled by day and layer (for example, `day-6`, `api`, `ui`, `docs`).
* **Board View:** Organize work across `Backlog`, `In Progress`, `In Review / Testing`, and `Done` on [GitHub Projects](https://github.com/L-Suri/pyplay-ai-triage/projects).
* **Commit Traceability:** Reference issue numbers (such as `Closes #1`) in commit messages or PRs so reviewers can trace requirements to code and test results.
