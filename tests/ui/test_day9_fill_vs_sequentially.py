from pathlib import Path
from playwright.sync_api import Page, expect


def test_fill_vs_press_sequentially_on_lab(page: Page) -> None:
    app_url = Path("sample_app/index.html").resolve().as_uri()
    page.goto(app_url)

    issue_input = page.get_by_label("Issue Title")
    add_button = page.get_by_role("button", name="Add Issue")
    status = page.get_by_role("status")

    issue_input.fill("Login redirect loop on mobile")
    expect(issue_input).to_have_value("Login redirect loop on mobile")
    add_button.click()
    expect(status).to_contain_text("Added: Login redirect loop on mobile [Medium]")
    expect(page.get_by_text("Login redirect loop on mobile (Medium - Open)")).to_be_visible()

    issue_input.press_sequentially("Search filter lags on large list", delay=20)
    expect(issue_input).to_have_value("Search filter lags on large list")
    add_button.click()
    expect(status).to_contain_text("Added: Search filter lags on large list [Medium]")
    expect(page.get_by_text("Search filter lags on large list (Medium - Open)")).to_be_visible()
