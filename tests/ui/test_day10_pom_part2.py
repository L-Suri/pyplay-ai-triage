import pytest
from playwright.sync_api import Page, expect
from pages.triage_page import TriagePage


@pytest.fixture
def triage_page(page: Page) -> TriagePage:
    triage = TriagePage(page)
    triage.open()
    return triage


def test_pom_part2_first_slice(triage_page: TriagePage) -> None:
    triage_page.add_issue("API timeout on retry")
    expect(triage_page.issue_item("API timeout on retry (Medium - Open)")).to_be_visible()
