"""Page Object for the SauceDemo login page (https://www.saucedemo.com/)."""
from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    # Different locator strategies are used on purpose (ID, NAME, CSS, XPath).
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//input[@id='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE_BUTTON = (By.CSS_SELECTOR, ".error-button")
    LOGIN_LOGO = (By.CLASS_NAME, "login_logo")

    def open(self, path=""):
        super().open(path)
        self.wait_until_loaded()
        return self

    def wait_until_loaded(self):
        self.find(self.LOGIN_BUTTON)
        return self

    def enter_username(self, username):
        self.type(self.USERNAME, username)

    def enter_password(self, password):
        self.type(self.PASSWORD, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Fill both fields and submit. Returns nothing - the caller decides
        which page is expected next (inventory on success, same page on error)."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def login_as(self, username=config.USERNAME, password=config.PASSWORD, timeout=None):
        """Successful login shortcut that returns the InventoryPage."""
        from pages.inventory_page import InventoryPage
        self.login(username, password)
        inventory = InventoryPage(self.driver, timeout or self.timeout)
        inventory.wait_until_loaded()
        return inventory

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self, timeout=None):
        return self.is_visible(self.ERROR_MESSAGE, timeout)

    def close_error(self):
        self.click(self.ERROR_CLOSE_BUTTON)

    def is_on_login_page(self):
        return self.is_visible(self.LOGIN_BUTTON)
