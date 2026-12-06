"""Module 2 - Product Inventory (TC-PROD-001 .. TC-PROD-013)."""
import pytest

from config import config

pytestmark = [pytest.mark.inventory, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_prod_001_inventory_page_loads(inventory_page):
    assert inventory_page.get_page_title() == "Products"
    assert inventory_page.is_visible(inventory_page.INVENTORY_LIST)
    assert inventory_page.get_text(inventory_page.APP_LOGO) == "Swag Labs"


@pytest.mark.positive
def test_tc_prod_002_product_count(inventory_page):
    assert inventory_page.get_product_count() == config.EXPECTED_PRODUCT_COUNT


@pytest.mark.positive
def test_tc_prod_003_product_names_visible(inventory_page):
    names = inventory_page.get_product_names()
    assert sorted(names) == sorted(config.PRODUCTS.keys())
    assert all(name for name in names)


@pytest.mark.positive
def test_tc_prod_004_product_prices_displayed(inventory_page):
    """Data validation: each product shows its correct price (XPath lookup)."""
    for name, expected_price in config.PRODUCTS.items():
        assert inventory_page.get_price_of(name) == expected_price, name
    assert all(price > 0 for price in inventory_page.get_product_prices())


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_prod_005_add_one_product(inventory_page):
    inventory_page.add_to_cart("Sauce Labs Backpack")

    assert inventory_page.wait_for_cart_count(1)
    assert inventory_page.get_button_text("Sauce Labs Backpack", in_cart=True) == "Remove"


@pytest.mark.positive
def test_tc_prod_006_add_multiple_products(inventory_page):
    products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie"]
    inventory_page.add_products(products)

    assert inventory_page.wait_for_cart_count(len(products))


@pytest.mark.positive
def test_tc_prod_007_remove_product_from_inventory(inventory_page):
    inventory_page.add_products(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    assert inventory_page.wait_for_cart_count(2)

    inventory_page.remove_from_cart("Sauce Labs Backpack")

    assert inventory_page.wait_for_cart_count(1)
    assert inventory_page.get_button_text("Sauce Labs Backpack", in_cart=False) == "Add to cart"


SORT_CASES = [
    pytest.param("az", "name", False, id="TC-PROD-008-sort-A-to-Z"),
    pytest.param("za", "name", True, id="TC-PROD-009-sort-Z-to-A"),
    pytest.param("lohi", "price", False, id="TC-PROD-010-sort-price-low-to-high"),
    pytest.param("hilo", "price", True, id="TC-PROD-011-sort-price-high-to-low"),
]


@pytest.mark.positive
@pytest.mark.parametrize("option,field,descending", SORT_CASES)
def test_tc_prod_sorting(inventory_page, option, field, descending):
    inventory_page.sort_by(option)

    values = (inventory_page.get_product_names() if field == "name"
              else inventory_page.get_product_prices())
    assert values == sorted(values, reverse=descending)
    assert len(values) == config.EXPECTED_PRODUCT_COUNT
    assert inventory_page.get_selected_sort() == option


@pytest.mark.positive
def test_tc_prod_012_product_descriptions(inventory_page):
    descriptions = inventory_page.get_product_descriptions()
    assert len(descriptions) == config.EXPECTED_PRODUCT_COUNT
    assert all(len(text) > 10 for text in descriptions)


@pytest.mark.positive
def test_tc_prod_013_product_details_and_browser_back(inventory_page, driver):
    """Detail page shows the same name/price; browser back() returns to list."""
    name, price = inventory_page.open_product_details("Sauce Labs Fleece Jacket")
    assert "inventory-item.html" in driver.current_url
    assert name == "Sauce Labs Fleece Jacket"
    assert price == config.PRODUCTS["Sauce Labs Fleece Jacket"]

    inventory_page.go_back()

    inventory_page.wait_until_loaded()
    assert "inventory.html" in driver.current_url
