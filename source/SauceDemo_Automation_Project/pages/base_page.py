"""BasePage: the parent of every Page Object.

It wraps raw Selenium calls in small, reusable, *explicitly waited* methods so
that no test or page object ever needs time.sleep(). It also holds the parts of
the UI shared by every logged-in page (header cart icon, burger menu, logout).
"""
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    # ---- Shared header / menu locators (present on every logged-in page) ----
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    APP_LOGO = (By.CLASS_NAME, "app_logo")

    def __init__(self, driver, timeout=config.EXPLICIT_WAIT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(
            driver, timeout, ignored_exceptions=[StaleElementReferenceException]
        )

    # ------------------------------------------------------------------ nav --
    def open(self, path=""):
        self.driver.get(config.BASE_URL + path)
        return self

    def refresh(self):
        self.driver.refresh()

    def go_back(self):
        self.driver.back()

    @property
    def current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, fragment, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(EC.url_contains(fragment))
            return True
        except TimeoutException:
            return False

    # ------------------------------------------------------------- elements --
    def find(self, locator):
        """Wait until the element is visible, then return it."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Wait until at least one element is visible, then return all matches."""
        try:
            return self.wait.until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            return []

    def click(self, locator, attempts=3):
        """Click with an explicit wait.

        Handles the two classic flaky-click problems:
        * ElementClickInterceptedException - e.g. the slide-in menu animation
          is still covering the element -> wait and retry.
        * StaleElementReferenceException - React re-rendered the node -> refind.
        As a last resort a JavaScript click is used.
        """
        last_error = None
        for _ in range(attempts):
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except (ElementClickInterceptedException, StaleElementReferenceException) as err:
                last_error = err
        element = self.find(locator)
        try:
            self.driver.execute_script("arguments[0].click();", element)
        except Exception:  # pragma: no cover - re-raise the original problem
            raise last_error

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text.strip()

    def get_texts(self, locator):
        return [el.text.strip() for el in self.find_all(locator)]

    def get_attribute(self, locator, name):
        return self.find(locator).get_attribute(name)

    def is_visible(self, locator, timeout=None):
        """Return True/False instead of raising - exception handling in one place."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_not_present(self, locator, timeout=None):
        """True when the element is absent or hidden (e.g. cart badge after removal)."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def count(self, locator):
        """Count matching elements right now (no wait, never raises)."""
        try:
            return len(self.driver.find_elements(*locator))
        except NoSuchElementException:
            return 0

    # --------------------------------------------------------- shared header --
    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def get_cart_count(self):
        """Number shown on the cart badge; 0 when the badge is not displayed."""
        if self.count(self.CART_BADGE) == 0:
            return 0
        return int(self.get_text(self.CART_BADGE))

    def wait_for_cart_count(self, expected):
        """Wait until the badge shows the expected number (0 = badge hidden)."""
        try:
            if expected == 0:
                return self.is_not_present(self.CART_BADGE)
            self.wait.until(EC.text_to_be_present_in_element(self.CART_BADGE, str(expected)))
            return self.get_cart_count() == expected
        except TimeoutException:
            return False

    def go_to_cart(self):
        self.click(self.CART_LINK)
        from pages.cart_page import CartPage  # local import avoids circular import
        return CartPage(self.driver).wait_until_loaded()

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        from pages.login_page import LoginPage
        page = LoginPage(self.driver)
        page.wait_until_loaded()
        return page
