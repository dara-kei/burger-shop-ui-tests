from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class BurgersPage(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name="Juicy Burgers"), "Burgers page unique element")
        super().__init__(page, unique_el, "Burgers Page")




