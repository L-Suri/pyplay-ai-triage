import json
from pathlib import Path
import urllib.request
from playwright.sync_api import Page, expect


def test_hybrid_issues_api_and_sample_app_ui(page: Page) -> None:
    # 1. Verify mock triage API response and JSON structure
    with urllib.request.urlopen("http://127.0.0.1:8000/issues", timeout=5) as response:
        assert response.status == 200
        payload = json.loads(response.read().decode("utf-8"))

    assert isinstance(payload, list)
    assert len(payload) >= 2

    first_issue = payload[0]
    assert {"id", "title", "severity", "status"}.issubset(first_issue.keys())
    assert first_issue["title"] == "Login timeout on retry"

    # 2. Open sample_app/index.html in Playwright and verify UI renders
    app_file = Path(__file__).resolve().parent.parent / "sample_app" / "index.html"
    assert app_file.exists(), f"Missing UI file: {app_file}"

    page.goto(app_file.as_uri())
    expect(page.locator("body")).to_be_visible()
    body_text = page.locator("body").inner_text().strip()
    assert len(body_text) > 0
