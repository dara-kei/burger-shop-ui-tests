from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.navigation_pages.home_page import MainPage

class TestNavigation:

    def test_successful_navigation_by_pages(self, browser: Browser):
        browser.open_url(TEST_APP_URL)

