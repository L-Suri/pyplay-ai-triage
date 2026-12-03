from pathlib import Path
from playwright.sync_api import Page, expect


def test_add_issue_with_severity_and_resolve(page: Page) -> None:
    app_url = Path("sample_app/index.html").resolve().as_uri()
    page.goto(app_url)

    page.get_by_label("Issue Title").fill("Checkout API 500 error")
    page.get_by_label("Severity").select_option("High")
    page.get_by_role("button", name="Add Issue").click()

    expect(page.get_by_role("status")).to_have_text("Added: Checkout API 500 error [High]")
    expect(page.get_by_text("Checkout API 500 error (High - Open)")).to_be_visible()

    page.get_by_role("button", name="Resolve").click()
    expect(page.get_by_text("Checkout API 500 error (High - Resolved)")).to_be_visible()
