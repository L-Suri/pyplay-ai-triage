# Roadmap & Progress Log — PyPlay-AI-Triage

## Overview
This document tracks daily engineering milestones, verification results, and key technical decisions for **PyPlay-AI-Triage** (`L-Suri/pyplay-ai-triage`), replacing external trial documentation with permanent version-controlled records.

## Milestone Tracker

| Day / Phase | Focus Area | Key Deliverables | Status | Verification / Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Day 1** | Environment & Playwright Setup | Python, VS Code, `.venv`, `pytest-playwright`, Chromium & smoke test | Completed | Smoke test passes via `python -m pytest` |
| **Day 2** | Python Core for QA | JSON payload parser helper & unit tests | Completed | `test_parse_delivered_orders` passing |
| **Day 3** | Error Handling & `.env` Secrets | `try/except`, `python-dotenv`, `.env.example`, `utils/config.py` | Completed | Env-backed base URLs & timeout configured |
| **Day 4** | REST API Testing Basics & POM | `ApiClient` (`GET` & `POST`), 3 API tests, `BasePage` & `HomePage` UI test | Completed | Baseline suite passing (`1` parser, `3` API, `1` UI) |
| **Day 5** | Pytest Framework Mastery | Shared `api_client` fixture (`conftest.py`), markers (`pytest.ini`), parametrization, 2 negative API tests | Completed | 10 passed in full run; 3 negative cases pass under `-m negative` (`b6c90b1`) |
| **Day 6–7** | Repo & Portfolio Polish | Git branching/commits, clean `README.md`, GitHub Issues/Project board links | Next Up | Ready to tackle |

## Notable Findings & Root-Cause Notes
* **Playwright DOM & Aria Snapshot Inspection (`example.com`):** A `to_be_visible()` assertion on `get_by_role("heading", name="Example Domain")` timed out after 5000ms. Inspecting Playwright's Aria snapshot showed the heading was absent while translated notices and the `Learn more` link were present; updating `HomePage` locators to match the live DOM resolved the failure.
* **Windows `.venv` Execution:** Running `python -m pytest -v` avoids entry-point launcher path issues in virtual environments on Windows.
* **`ApiClient` Method Parity:** Adding `post()` to `utils/api_client.py` using the same URL normalization, timeout, and `raise_for_status()` pattern as `get()` unblocked `POST /posts` verification.
* **Pytest Marker & Negative Test Isolation:** Registering `api`, `ui`, `smoke`, and `negative` in `pytest.ini` and asserting `requests.HTTPError` with status code `404` lets you run targeted subsets like `python -m pytest -v -m negative` without touching UI browser tests.
