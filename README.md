# PyPlay-AI-Triage

[![Tests](https://github.com/L-Suri/pyplay-ai-triage/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/L-Suri/pyplay-ai-triage/actions/workflows/tests.yml)

A Python quality engineering and test automation portfolio project combining **Pytest**, **Playwright** (Page Object Model), **REST API testing** (`requests`), and **environment-driven configuration** (`python-dotenv`).

## Project Documentation & Work Tracking
* **Test Architecture:** [`docs/test-architecture.md`](docs/test-architecture.md) — Project layout, configuration conventions, `ApiClient` design, POM structure, and testing patterns.
* **Roadmap & Progress Log:** [`docs/roadmap-and-progress.md`](docs/roadmap-and-progress.md) — Daily milestone status, test verification counts, and technical triage notes.
* **Issues (Jira Substitute):** [GitHub Issues](https://github.com/L-Suri/pyplay-ai-triage/issues) — Tasks, milestones, and negative/edge test items labeled by day and test layer.
* **Project Board (Kanban / Status):** [GitHub Projects](https://github.com/L-Suri/pyplay-ai-triage/projects) — Workflow tracking across `Backlog`, `In Progress`, `In Review / Testing`, and `Done`.

## Tech Stack & Patterns
* **Test Runner:** [Pytest](https://docs.pytest.org) with shared fixtures in `tests/conftest.py`, custom markers in `pytest.ini` (`api`, `ui`, `smoke`, `negative`), and `@pytest.mark.parametrize`.
* **API Testing:** `ApiClient` (`utils/api_client.py`) wrapping `requests.Session` for `GET` and `POST` checks, schema/value assertions, and negative HTTP error (`404`) verification.
* **UI Testing:** [Playwright](https://playwright.dev/python) with Chromium and Page Object Model classes (`pages/base_page.py`, `pages/home_page.py`).
* **Config & Secrets:** `python-dotenv` with `utils/config.py` and `.env.example` (keep real secrets out of version control).

## Setup & Running Tests

1. Create and activate a virtual environment, then install dependencies:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   python -m playwright install chromium
   ```
2. Copy `.env.example` to `.env` if you want to override default URLs or timeouts.
3. Run the test suite:
   ```powershell
   python -m pytest -v
   python -m pytest -v -m negative
   python -m pytest -v -m "not negative"
   ```

## Repository Structure
* `docs/` — Architecture reference and roadmap/progress tracking
* `pages/` — Playwright Page Object Model classes (`BasePage`, `HomePage`)
* `tests/api/` — Payload parsing and REST API test suites
* `tests/ui/` — Playwright UI test suite
* `utils/` — `ApiClient` and environment configuration (`config.py`)
* `pytest.ini` — Pytest test paths and marker definitions
