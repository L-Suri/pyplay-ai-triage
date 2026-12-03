from pathlib import Path
from playwright.sync_api import Page, expect


def test_add_issue_to_sandbox_list(page: Page) -> None:
    app_url = Path("sample_app/index.html").resolve().as_uri()
    page.goto(app_url)

    page.get_by_label("Issue Title").fill("Login timeout on retry")
    page.get_by_role("button", name="Add Issue").click()

    expect(page.get_by_role("status")).to_contain_text("Added: Login timeout on retry")
    expect(page.get_by_role("listitem")).to_contain_text("Login timeout on retry")
