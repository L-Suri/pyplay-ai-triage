# Roadmap & Progress Log — PyPlay-AI-Triage

## Milestone Summary
- **Days 1–5 (Core Setup & Test Suite):** Completed — Python `.venv`, Pytest markers/fixtures, `ApiClient` (`requests`), Playwright POM (`BasePage`, `HomePage`), negative/edge coverage, and 10 passing tests (`python -m pytest -v`).
- **Days 6–7 (Documentation, Tracking & Polish):** Completed — Linked GitHub Issues and GitHub Projects in `docs/test-architecture.md` and `README.md`, added `.env` local override guidance, and logged `ISSUE-001` (`docs/issues/ISSUE-001-pytest-fixture-warning.md`) in Git.

## Latest Verification Snapshot
- **Full Suite (`python -m pytest -v`):** `10 passed, 1 warning` (`PytestRemovedIn10Warning` tracked in `docs/issues/ISSUE-001-pytest-fixture-warning.md`).
- **Negative Marker (`python -m pytest -v -m negative`):** `3 passed`.
- **Non-Negative Marker (`python -m pytest -v -m "not negative"`):** `7 passed`.

## Work Tracking & References
- **Test Architecture:** [`docs/test-architecture.md`](test-architecture.md)
- **Logged Issue Record:** [`docs/issues/ISSUE-001-pytest-fixture-warning.md`](issues/ISSUE-001-pytest-fixture-warning.md)
- **GitHub Issues:** https://github.com/L-Suri/pyplay-ai-triage/issues
- **GitHub Projects:** https://github.com/L-Suri/pyplay-ai-triage/projects
