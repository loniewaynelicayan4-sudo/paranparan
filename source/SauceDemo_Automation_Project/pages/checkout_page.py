"""Page Object for Checkout: Your Information (/checkout-step-one.html)."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_until_loaded(self):
        self.wait_for_url_contains("checkout-step-one.html")
        self.find(self.FIRST_NAME)
        return self

    def fill_information(self, first_name, last_name, postal_code):
        # Empty strings are allowed on purpose: negative tests leave fields blank.
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def continue_to_overview(self, first_name, last_name, postal_code):
        from pages.overview_page import OverviewPage
        self.fill_information(first_name, last_name, postal_code)
        self.click_continue()
        return OverviewPage(self.driver).wait_until_loaded()

    def cancel(self):
        from pages.cart_page import CartPage
        self.click(self.CANCEL_BUTTON)
        return CartPage(self.driver).wait_until_loaded()

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
