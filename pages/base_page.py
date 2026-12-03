from playwright.sync_api import Page, Locator


class BasePage:
    """Shared browser actions for Page Object Model classes."""

    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def get_title(self) -> str:
        return self.page.title()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()
