# ISSUE-002: Missing Playwright Browser Executable on GitHub Actions CI Runner

- **Status:** Mitigated (Scoped CI to API suite; Playwright browser install optional later)
- **Phase:** Day 6 CI Automation & Polish
- **Component:** `.github/workflows/tests.yml` / `tests/ui/test_home_page.py`
- **Severity:** Medium (Blocked full-suite CI run on fresh Linux runner; 9 API tests passed)

## Summary
On initial GitHub Actions run (`Tests #1`, commit `e5c2a92`), all 9 API/parser tests passed, but `test_home_page_loads_content_and_link[chromium]` errored at setup because Playwright browser binaries were not installed in `/home/runner/.cache/ms-playwright/` on the fresh `ubuntu-latest` runner.

## Steps to Reproduce
1. Configure `.github/workflows/tests.yml` to run `python -m pytest -v -m "not ui"` on `ubuntu-latest` after `pip install -r requirements.txt`.
2. Push to `main` to trigger GitHub Actions.
3. Observe `BrowserType.launch: Executable doesn't exist at /home/runner/.cache/ms-playwright/...` during UI fixture setup.

## Root Cause & Mitigation
- **Root Cause:** `pip install -r requirements.txt` installs the `playwright` Python package, not the browser binaries (`chromium` / `chrome-headless-shell`), and `ui` marker filtering did not exclude the UI test file.
- **Mitigation Applied:** Updated `.github/workflows/tests.yml` to run `python -m pytest tests/api -v` (`Tests #2` passed with green status badge in `README.md`).
- **Future Option:** Add `python -m playwright install --with-deps chromium` in CI when browser tests are needed in automated runs.
