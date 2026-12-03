# ISSUE-001: PytestRemovedIn10Warning on UI Test Fixture

- **Status:** Open / Triaged (Tracked in Git & GitHub Issues)
- **Phase:** Days 1-5 Setup & Test Verification
- **Component:** `tests/ui/test_home_page.py` / Pytest Fixtures
- **Severity:** Low (Non-blocking warning; test passes)
- **Related Command:** `python -m pytest -v`

## Summary
Running the full test suite passes (`10 passed`), but `tests/ui/test_home_page.py::test_home_page_loads_content_and_link[chromium]` emits a `PytestRemovedIn10Warning` indicating that session/class-scoped fixtures defined as instance methods are deprecated and will not share instance attributes reliably in Pytest 10.

## Root Cause
A fixture (such as a `base_url` or setup fixture on a test class) was written as a regular instance method rather than a standalone module/session fixture or `@classmethod` setting attributes on `cls`.

## Steps to Reproduce
1. Activate `.venv` in `C:\PyPlay-AI-Triage`.
2. Run `python -m pytest -v`.
3. Observe the warning summary at the end of the run even though all 10 tests pass.

## Triage & Resolution Plan
1. Inspect fixture definitions in `tests/conftest.py` and `tests/ui/test_home_page.py`.
2. Refactor the fixture to a standalone fixture or `@classmethod` per Pytest guidance.
3. Re-run `python -m pytest -v` and confirm `0` deprecation warnings.

## Verification & Commit Traceability
- Baseline run verified: `10 passed, 1 warning in 8.30s`.
- Update this file with the fix commit hash once resolved.
