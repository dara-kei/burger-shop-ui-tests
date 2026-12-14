from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.elements.modal import Modal
from framework.ui.pages.base_page import BasePage


class RegisterForm(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name="Burger Shop"), "Auth form unique element")
        super().__init__( page, unique_el, "Auth Form")
        self._form = Modal(page, page.locator("#auth-modal"), "Auth modal")
        self._input_full_name = Input(page, self._form.locator.get_by_label("Full Name"), "Full name input")
        self._input_email = Input(page, self._form.locator.locator("#register-email"), "Email input")
        self._input_password = Input(page, self._form.locator.locator("#register-password"), "Password input")
        self._register_btn = Button(page, self._form.locator.get_by_role("button", name="Register"), "Register button")
        self._register_success_message = Label(page, self._form.locator.locator("#register-success"), "Success message")
        self._login_link = Button(page, self._form.locator.locator("#switch-to-login"), "Login link")
        self._close_btn = Button(page, self._form.locator.locator("#auth-close"),"Form Close button")

    @step("Enter full name: {name}")
    def enter_name(self, name):
        self._input_full_name.type_text(name)

    @step("Enter email: {email}")
    def enter_email(self, email):
        self._input_email.type_text(email)

    @step("Enter password")
    def enter_password(self, password):
        self._input_password.type_text(password)

    @step("Click the Register button")
    def click_register_button(self):
        self._register_btn.click()

    @step("Get registration success message")
    def get_success_message(self):
        return self._register_success_message.get_text()

    @step("Switch to the Login form")
    def switch_to_login(self):
        self._login_link.click()

    @step("Close the Register form")
    def close_register_form(self):
        self._close_btn.click()


