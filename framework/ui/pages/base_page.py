import logging

from playwright.sync_api import Locator, Page

from framework.ui.constants.elements import WaitForState
from framework.ui.constants.timeouts import Timeouts
from framework.ui.decorators.decorators import step
from framework.ui.elements.base_element import BaseElement
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label

logger = logging.getLogger(__name__)


class BasePage:

    def __init__(self, page: Page, unique_element: BaseElement, name: str):
        if not isinstance(unique_element, BaseElement):
            raise TypeError("unique_element must be an instance of BaseElement")
        self._page = page
        self._name = name
        self._unique_element = unique_element
        self._cart_button = Button(page, page.locator("#cart-icon"), "Cart Button")
        self._register_button = Button(page, page.get_by_role("button", name="Register"), "Register Button")
        self._login_button = Button(page, page.get_by_role("button", name="Login"), "Login Button")
        self._logout_btn = Button(page, page.locator("#logout-btn"), "Logout button")
        self._user_display_name = Label(page, page.locator("#user-display-name"), "Active user display name")


    @property
    def name(self) -> str:
        return self._name

    @property
    def page(self) -> Page:
        return self._page

    @page.setter
    def page(self, value: Page) -> None:
        self._page = value

    def get_title(self) -> str:
        return self.page.title()

    def is_page_open(self) -> bool:
        """Non-blocking visibility snapshot (matches JS isPageOpened)."""
        return self._unique_element.state.is_displayed()


    def wait_for_page_to_load(self) -> None:
        """Wait for the page's unique element to become visible."""
        logger.debug(f"Waiting for page '{self.name}' to load")
        try:
            self._unique_element.state.wait_for_displayed(timeout=Timeouts.WAIT_PAGE_LOAD)
            logger.debug(f"Page '{self.name}' loaded")
        except Exception as e:
            logger.error(f"Page '{self.name}' was not loaded: {str(e)}")
            raise

    def _navigation_link(self, text: str) -> Label:
        return Label(self.page, self.page.get_by_role("link", name=text, exact=True), f"Navigation link: {text}")

    def click_navigation_link(self, navigation_text: str) -> None:
        self._navigation_link(navigation_text).click()

    def _get_product_button(self, product_name):
        return self.page.locator(f'[data-name="{product_name}"]')

    @step("Add product to cart: {product_name}")
    def add_to_cart(self, product_name):
        self._get_product_button(product_name).click()

    @step("Open the shopping cart")
    def open_cart(self):
        self._cart_button.click()

    @step("Open the Register form")
    def open_register_form(self):
        self._register_button.click()

    @step("Open the Login form")
    def open_login_form(self):
        self._login_button.click()

    @step("Click the Logout button")
    def click_logout_button(self):
        self._logout_btn.click()

    @step("Wait for user name to be displayed")
    def wait_for_user_name_displayed(self):
        self._user_display_name.state.wait_for_displayed()

    @step("Check that the user name is displayed")
    def user_name_displayed(self):
        return self._user_display_name.state.is_displayed()

    @step("Get active user name")
    def get_active_user_name(self):
        return self._user_display_name.get_text()