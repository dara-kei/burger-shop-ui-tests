from playwright.sync_api import Page

from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class CartForm(BasePage):
    def __init__(self, page: Page):
        unique_el = Label(page, page.get_by_role("heading", name="Your Order"), "Cart form unique_el")
        super().__init__(page, unique_el, "Cart Form")
        self._add_to_planner_btn = Button(page, page.get_by_role("button", name="Add to Planner"), "Add to planner button")
        self._clear_cart_btn = Button(page, page.get_by_role("button", name="Clear Cart"), "Clear cart button")
        self._checkout_btn = Button(page, page.get_by_role("button", name="Checkout"), "Checkout button")
        self.cart_items = page.locator(".cart-item")

    def get_cart_item(self, product_name):
        return self.cart_items.filter(has_text=product_name)

    def increase_quantity(self, product_name):
        item = self.get_cart_item(product_name)
        item.locator(".quantity-btn.plus").click()

    def decrease_quantity(self, product_name):
        item = self.get_cart_item(product_name)
        item.locator(".quantity-btn.minus").click()

    def get_quantity(self, product_name):
        item = self.get_cart_item(product_name)
        return item.locator(".quantity-value")

    def click_add_to_planner(self):
        self._add_to_planner_btn.click()

    def click_clear_cart(self):
        self._clear_cart_btn.click()

    def click_checkout(self):
        self._checkout_btn.click()



