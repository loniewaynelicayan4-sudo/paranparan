"""Page Objects for Checkout: Overview (/checkout-step-two.html)
and Checkout: Complete! (/checkout-complete.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import parse_price


class OverviewPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_QUANTITIES = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    PAYMENT_INFO_LABEL = (By.CSS_SELECTOR, "[data-test='payment-info-label']")
    PAYMENT_INFO_VALUE = (By.CSS_SELECTOR, "[data-test='payment-info-value']")
    SHIPPING_INFO_LABEL = (By.CSS_SELECTOR, "[data-test='shipping-info-label']")
    SHIPPING_INFO_VALUE = (By.CSS_SELECTOR, "[data-test='shipping-info-value']")
    CANCEL_BUTTON = (By.ID, "cancel")
    FINISH_BUTTON = (By.ID, "finish")

    def wait_until_loaded(self):
        self.wait_for_url_contains("checkout-step-two.html")
        self.find(self.TOTAL)
        return self

    def get_item_names(self):
        return self.get_texts(self.ITEM_NAMES)

    def get_item_prices(self):
        return [parse_price(t) for t in self.get_texts(self.ITEM_PRICES)]

    def get_subtotal(self):
        return parse_price(self.get_text(self.SUBTOTAL))

    def get_tax(self):
        return parse_price(self.get_text(self.TAX))

    def get_total(self):
        return parse_price(self.get_text(self.TOTAL))

    def get_payment_info(self):
        return self.get_text(self.PAYMENT_INFO_LABEL), self.get_text(self.PAYMENT_INFO_VALUE)

    def get_shipping_info(self):
        return self.get_text(self.SHIPPING_INFO_LABEL), self.get_text(self.SHIPPING_INFO_VALUE)

    def cancel(self):
        from pages.inventory_page import InventoryPage
        self.click(self.CANCEL_BUTTON)
        return InventoryPage(self.driver).wait_until_loaded()

    def finish(self):
        self.click(self.FINISH_BUTTON)
        return CompletePage(self.driver).wait_until_loaded()


class CompletePage(BasePage):
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    COMPLETE_TEXT = (By.CSS_SELECTOR, "[data-test='complete-text']")
    PONY_IMAGE = (By.CSS_SELECTOR, "[data-test='pony-express']")
    BACK_HOME = (By.ID, "back-to-products")

    def wait_until_loaded(self):
        self.wait_for_url_contains("checkout-complete.html")
        self.find(self.COMPLETE_HEADER)
        return self

    def get_header(self):
        return self.get_text(self.COMPLETE_HEADER)

    def get_message(self):
        return self.get_text(self.COMPLETE_TEXT)

    def is_pony_image_displayed(self):
        return self.is_visible(self.PONY_IMAGE)

    def back_home(self):
        from pages.inventory_page import InventoryPage
        self.click(self.BACK_HOME)
        return InventoryPage(self.driver).wait_until_loaded()
