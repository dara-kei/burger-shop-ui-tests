from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.elements.modal import Modal
from framework.ui.pages.base_page import BasePage


class LoginForm(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name="Burger Shop"), "Auth form unique element")
        super().__init__( page, unique_el, "Auth Form")
        self._form = Modal(page, page.locator("#auth-modal"), "Auth modal")
        self._input_email = Input(page, self._form.locator.locator("#login-email"), "Email input")
        self._input_password = Input(page, self._form.locator.locator("#login-password"), "Password input")
        self._login_btn = Button(page, self._form.locator.get_by_role("button", name="Login"), "Login button")
        self._login_success_message = Label(page, self._form.locator.locator("#login-success"), "Login successful message")
        self._register_link = Button(page, self._form.locator.locator("#switch-to-register"), "Register link")
        self._close_btn = Button(page, self._form.locator.locator("#auth-close"), "Form Close button")


    @step("Enter email: {email}")
    def enter_email(self, email):
        self._input_email.type_text_with_clear(email)

    @step("Enter password")
    def enter_password(self, password):
        self._input_password.type_text_with_clear(password)

    @step("Click the Login button")
    def click_login_button(self):
        self._login_btn.click()

    @step("Get login success message")
    def get_login_success_message(self):
        return self._login_success_message.get_text()

    @step("Switch to the Register form")
    def switch_to_register(self):
        self._register_link.click()

    @step("Close the Login form")
    def close_login_form(self):
        self._close_btn.click()

