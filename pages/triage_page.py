from pathlib import Path
from playwright.sync_api import Locator, Page


class TriagePage:
    """Page Object for the local issue-triage practice UI."""

    def __init__(self, page: Page, html_path: str = "sample_app/index.html") -> None:
        self.page = page
        self.html_path = html_path
        self.issue_title_input: Locator = page.get_by_label("Issue Title")
        self.add_issue_button: Locator = page.get_by_role("button", name="Add Issue")
        self.status_banner: Locator = page.get_by_role("status")

    def open(self) -> None:
        app_url = Path(self.html_path).resolve().as_uri()
        self.page.goto(app_url)

    def add_issue(self, title: str, sequential: bool = False, delay_ms: int = 20) -> None:
        if sequential:
            self.issue_title_input.press_sequentially(title, delay=delay_ms)
        else:
            self.issue_title_input.fill(title)
        self.add_issue_button.click()

    def issue_item(self, text: str) -> Locator:
        return self.page.get_by_text(text)
