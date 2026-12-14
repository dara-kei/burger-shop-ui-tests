import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
import time


class TestAddProduct:

    @pytest.mark.parametrize("entered_day_of_week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    def test_adding_burger_to_planner(self, browser: Browser, entered_day_of_week):
        browser.open_url(TEST_APP_URL)
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        main_page.add_to_cart("Classic Cheeseburger")
        cart_form = MainPage(browser.page).cart_form
        cart_form.wait_for_page_to_load()
        cart_form.increase_quantity("Classic Cheeseburger")
        dialog_messages = browser.dialog.register_dialog_handler(
            browser.dialog.type_and_accept,
            prompt_text=entered_day_of_week
        )

        cart_form.click_add_to_planner()

        assert dialog_messages[-1] == f"Added to {entered_day_of_week}!"










