from pathlib import Path
from playwright.sync_api import Page, expect


def test_empty_input_error_and_input_reset_after_add(page: Page) -> None:
    app_url = Path("sample_app/index.html").resolve().as_uri()
    page.goto(app_url)

    issue_input = page.get_by_label("Issue Title")
    add_button = page.get_by_role("button", name="Add Issue")
    status = page.get_by_role("status")

    add_button.click()
    expect(status).to_have_text("Please enter an issue title.")
    expect(status).to_have_attribute("data-state", "error")

    issue_input.fill("Payment timeout on checkout")
    expect(issue_input).to_have_value("Payment timeout on checkout")
    add_button.click()

    expect(issue_input).to_have_value("")
    expect(status).to_contain_text("Added: Payment timeout on checkout [Medium]")
    expect(status).to_have_attribute("data-state", "success")
    expect(status).not_to_have_text("Please enter an issue title.")
