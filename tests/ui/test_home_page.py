from playwright.sync_api import Page
from pages.home_page import HomePage


def test_home_page_loads_heading_and_link(page: Page):
    home = HomePage(page)
    home.load()

    assert "Example Domain" in home.get_title()
    home.assert_heading_visible()
    home.assert_more_info_link_visible()
