from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for https://example.com."""

    URL = "https://example.com"

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading = page.get_by_role("heading", name="Example Domain")
        self.more_info_link = page.get_by_role("link", name="Learn more")

    def load(self) -> None:
        self.open(self.URL)

    def assert_heading_visible(self) -> None:
        expect(self.heading).to_be_visible()

    def assert_more_info_link_visible(self) -> None:
        expect(self.more_info_link).to_be_visible()
