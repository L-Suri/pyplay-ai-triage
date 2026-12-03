from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for https://example.com."""

    URL = "https://example.com"

    def __init__(self, page: Page):
        super().__init__(page)
        self.doc_notice = page.get_by_text("This domain is for use in documentation examples")
        self.more_info_link = page.get_by_role("link", name="Learn more")

    def load(self) -> None:
        self.open(self.URL)

    def assert_doc_notice_visible(self) -> None:
        expect(self.doc_notice).to_be_visible()

    def assert_more_info_link_visible(self) -> None:
        expect(self.more_info_link).to_be_visible()
