from playwright.sync_api import Page, expect
from pages.triage_page import TriagePage


def test_pom_part1_add_issue_and_reset_input(page: Page) -> None:
    triage = TriagePage(page)
    triage.open()

    triage.add_issue("Checkout spinner hangs on retry")
    expect(triage.issue_title_input).to_have_value("")
    expect(triage.status_banner).to_contain_text("Added: Checkout spinner hangs on retry [Medium]")
    expect(triage.issue_item("Checkout spinner hangs on retry (Medium - Open)")).to_be_visible()


def test_pom_part1_empty_title_shows_error(page: Page) -> None:
    triage = TriagePage(page)
    triage.open()

    triage.add_issue("")
    expect(triage.status_banner).to_have_attribute("data-state", "error")
    expect(triage.status_banner).to_contain_text("Please enter an issue title.")
