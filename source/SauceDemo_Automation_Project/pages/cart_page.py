"""Page Object for the shopping cart page (/cart.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import parse_price, product_slug


class CartPage(BasePage):
    CART_LIST = (By.CSS_SELECTOR, "[data-test='cart-list']")
    CART_ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def wait_until_loaded(self):
        self.wait_for_url_contains("cart.html")
        self.find(self.CART_LIST)
        return self

    def get_item_count(self):
        self.find(self.CART_LIST)
        return self.count(self.CART_ITEMS)

    def get_item_names(self):
        return self.get_texts(self.ITEM_NAMES)

    def get_item_prices(self):
        return [parse_price(t) for t in self.get_texts(self.ITEM_PRICES)]

    def get_item_quantities(self):
        return [int(q) for q in self.get_texts(self.ITEM_QUANTITIES)]

    def remove_item(self, product_name):
        locator = (By.ID, f"remove-{product_slug(product_name)}")
        self.click(locator)
        self.is_not_present(locator)

    def continue_shopping(self):
        from pages.inventory_page import InventoryPage
        self.click(self.CONTINUE_SHOPPING)
        return InventoryPage(self.driver).wait_until_loaded()

    def checkout(self):
        from pages.checkout_page import CheckoutPage
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver).wait_until_loaded()
