from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from framework.utils.config_parser import get_config_value
from pages.category_pages.burger_page import BurgerPage


class TestAuth:

    def test_successful_register_and_login(self, browser: Browser, test_config):
        register_success_message = get_config_value(test_config, "register_message")
        login_success_message = get_config_value(test_config, "login_message")
        user_name = get_config_value(test_config, "user_name")
        user_email = get_config_value(test_config, "user_email")
        user_password = get_config_value(test_config, "user_password")
        browser.open_url(TEST_APP_URL)
        burger_page = BurgerPage(browser.page)
        burger_page.wait_for_page_to_load()
        burger_page.open_register_form()
        register_form = burger_page.register_form
        register_form.wait_for_page_to_load()
        register_form.enter_name(user_name)
        register_form.enter_email(user_email)
        register_form.enter_password(user_password)
        register_form.click_register_button()
        assert register_success_message in register_form.get_success_message()

        login_form = burger_page.login_form
        login_form.wait_for_page_to_load()
        login_form.enter_email(user_email)
        login_form.enter_password(user_password)
        login_form.click_login_button()
        assert login_success_message in login_form.get_login_success_message()
        burger_page.wait_for_user_name_displayed()
        assert burger_page.get_active_user_name() == user_name

        burger_page.click_logout_button()
        assert not burger_page.user_name_displayed()
