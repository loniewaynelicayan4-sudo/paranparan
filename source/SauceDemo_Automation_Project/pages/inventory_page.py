"""Page Object for the Products / inventory page (/inventory.html)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from utilities.helpers import parse_price, product_slug


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CSS_SELECTOR, "[data-test='inventory-list']")
    INVENTORY_ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_DESCRIPTIONS = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    ITEM_IMAGES = (By.CSS_SELECTOR, "img.inventory_item_img")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")

    # Product detail page (inventory-item.html?id=N)
    DETAIL_NAME = (By.CLASS_NAME, "inventory_details_name")
    DETAIL_PRICE = (By.CLASS_NAME, "inventory_details_price")
    DETAIL_BACK = (By.ID, "back-to-products")

    SORT_OPTIONS = {
        "az": "Name (A to Z)",
        "za": "Name (Z to A)",
        "lohi": "Price (low to high)",
        "hilo": "Price (high to low)",
    }

    def wait_until_loaded(self):
        self.wait_for_url_contains("inventory.html")
        self.find(self.INVENTORY_LIST)
        self.find_all(self.INVENTORY_ITEMS)
        return self

    # -------------------------------------------------------------- reading --
    def get_product_count(self):
        return len(self.find_all(self.INVENTORY_ITEMS))

    def get_product_names(self):
        return self.get_texts(self.ITEM_NAMES)

    def get_product_prices(self):
        return [parse_price(text) for text in self.get_texts(self.ITEM_PRICES)]

    def get_product_descriptions(self):
        return self.get_texts(self.ITEM_DESCRIPTIONS)

    def get_price_of(self, product_name):
        """XPath example: find a product card by its name, then read its price."""
        locator = (
            By.XPATH,
            f"//div[@data-test='inventory-item-name' and normalize-space()=\"{product_name}\"]"
            "/ancestor::div[@data-test='inventory-item']"
            "//div[@data-test='inventory-item-price']",
        )
        return parse_price(self.get_text(locator))

    def get_image_sources(self):
        return [img.get_attribute("src") for img in self.find_all(self.ITEM_IMAGES)]

    # ---------------------------------------------------------------- cart --
    @staticmethod
    def _add_button(product_name):
        return (By.ID, f"add-to-cart-{product_slug(product_name)}")

    @staticmethod
    def _remove_button(product_name):
        return (By.ID, f"remove-{product_slug(product_name)}")

    def add_to_cart(self, product_name):
        self.click(self._add_button(product_name))
        self.find(self._remove_button(product_name))  # wait for UI to switch

    def add_products(self, product_names):
        for name in product_names:
            self.add_to_cart(name)

    def remove_from_cart(self, product_name):
        self.click(self._remove_button(product_name))
        self.find(self._add_button(product_name))

    def get_button_text(self, product_name, in_cart):
        locator = self._remove_button(product_name) if in_cart else self._add_button(product_name)
        return self.get_text(locator)

    # ------------------------------------------------------------- sorting --
    def sort_by(self, option_value):
        """Select a sort option by its value: az, za, lohi, hilo."""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)
        # React re-renders the list; wait until the dropdown reports the new value
        self.wait.until(
            lambda d: Select(d.find_element(*self.SORT_DROPDOWN)).first_selected_option
            .get_attribute("value") == option_value
        )

    def get_selected_sort(self):
        """Value of the currently selected sort option (az, za, lohi, hilo)."""
        return Select(self.find(self.SORT_DROPDOWN)).first_selected_option.get_attribute("value")

    # -------------------------------------------------------- detail page --
    def open_product_details(self, product_name):
        link = (By.XPATH, f"//div[@data-test='inventory-item-name' and normalize-space()=\"{product_name}\"]")
        self.click(link)
        self.wait_for_url_contains("inventory-item.html")
        return self.get_text(self.DETAIL_NAME), parse_price(self.get_text(self.DETAIL_PRICE))

    def back_to_products(self):
        self.click(self.DETAIL_BACK)
        return self.wait_until_loaded()
