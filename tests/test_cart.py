import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.category_pages.burger_page import BurgerPage


class TestCart:

    @pytest.mark.parametrize("entered_day_of_week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    def test_adding_burger_to_planner(self, browser: Browser, entered_day_of_week):
        browser.open_url(TEST_APP_URL)
        burger_page = BurgerPage(browser.page)
        burger_page.wait_for_page_to_load()
        burger_page.add_to_cart("Classic Cheeseburger")
        cart_form = BurgerPage(browser.page).cart_form
        cart_form.wait_for_page_to_load()
        dialog_messages = browser.dialog.register_dialog_handler(
            browser.dialog.type_and_accept,
            prompt_text=entered_day_of_week
        )

        cart_form.click_add_to_planner()

        assert dialog_messages[-1] == f"Added to {entered_day_of_week}!"


    # def test_cart_add_update_and_clear(self, browser: Browser):
    #     browser.open_url(TEST_APP_URL)
    #     burger_page = BurgerPage(browser.page)
    #     burger_page.wait_for_page_to_load()
    #     burger_page.click_navigation_link("Hot Dogs")
    #     hot_dogs_page = HotDogPage(browser.page)
    #     hot_dogs_page.wait_for_page_to_load()








