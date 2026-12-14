from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage
from pages.cart_form import CartForm
from pages.login_form import LoginForm
from pages.register_form import RegisterForm


class MenuPlannerPage(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name="Advanced Menu Planner"), "Menu Planner page unique element")
        super().__init__(page, unique_el, "Menu Planner Page")
        self.cart_form = CartForm(page)
        self.login_form = LoginForm(page)
        self.register_form = RegisterForm(page)


