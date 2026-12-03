from pathlib import Path
from playwright.sync_api import Page, expect


def test_filter_status_and_clear_all_issues(page: Page) -> None:
    app_url = Path("sample_app/index.html").resolve().as_uri()
    page.goto(app_url)

    issue_input = page.get_by_label("Issue Title")
    add_button = page.get_by_role("button", name="Add Issue")
    filter_select = page.get_by_label("Filter Status")
    list_items = page.get_by_role("listitem")

    issue_input.fill("Login redirect loop")
    add_button.click()
    issue_input.fill("Stale cache banner")
    add_button.click()

    expect(list_items).to_have_count(2)

    first_item = list_items.filter(has_text="Login redirect loop")
    first_item.get_by_role("button", name="Resolve").click()
    expect(first_item).to_contain_text("(Medium - Resolved)")

    filter_select.select_option("Resolved")
    expect(list_items).to_have_count(1)
    expect(list_items.first).to_contain_text("Login redirect loop")

    filter_select.select_option("Open")
    expect(list_items).to_have_count(1)
    expect(list_items.first).to_contain_text("Stale cache banner")

    filter_select.select_option("All")
    expect(list_items).to_have_count(2)

    page.get_by_role("button", name="Clear All").click()
    expect(list_items).to_have_count(0)
    expect(page.get_by_role("status")).to_have_text("Cleared all issues.")
