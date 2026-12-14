from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

class CheckoutForm(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name= "Complete Your Order"), "Checkout Form Unique Element")
        super().__init__(page, unique_el, "Checkout Form")
        self._name_input = Input(page, page.locator("#name"), "Name Input")
        self._phone_input = Input(page, page.locator("#phone"), "Phone Input")
        self._address_input = Input(page, page.locator("#address"), "Address Input")
        self._special_instructions_input = Input(page, page.locator("#comment"), "Special instructions Input")
        self._cash_radio_button = Button(page, page.locator("#cash"), "Cash Radio Button")
        self._card_radio_button = Button(page, page.locator("#card"), "Card Radio Button")
        self._place_order_button = Button(page, page.get_by_role("button", name="Place Order"), "Place Order Button")
