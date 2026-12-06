"""Module 3 - Shopping Cart (TC-CART-001 .. TC-CART-008)."""
import pytest

from config import config

pytestmark = [pytest.mark.cart, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_cart_001_open_shopping_cart(inventory_page, driver):
    cart = inventory_page.go_to_cart()

    assert "cart.html" in driver.current_url
    assert cart.get_page_title() == "Your Cart"


@pytest.mark.positive
def test_tc_cart_002_selected_products_listed(cart_with_two_items):
    assert cart_with_two_items.get_item_names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


@pytest.mark.positive
def test_tc_cart_003_product_prices_and_quantities(cart_with_two_items):
    """Data validation: price matches the catalogue and quantity is 1 each."""
    names = cart_with_two_items.get_item_names()
    prices = cart_with_two_items.get_item_prices()
    assert prices == [config.PRODUCTS[n] for n in names]
    assert cart_with_two_items.get_item_quantities() == [1, 1]


@pytest.mark.positive
def test_tc_cart_004_remove_product_from_cart(cart_with_two_items):
    cart_with_two_items.remove_item("Sauce Labs Backpack")

    assert cart_with_two_items.get_item_names() == ["Sauce Labs Bike Light"]
    assert cart_with_two_items.wait_for_cart_count(1)


@pytest.mark.boundary
def test_tc_cart_005_remove_all_products(cart_with_two_items):
    cart_with_two_items.remove_item("Sauce Labs Backpack")
    cart_with_two_items.remove_item("Sauce Labs Bike Light")

    assert cart_with_two_items.get_item_count() == 0
    assert cart_with_two_items.wait_for_cart_count(0)


@pytest.mark.positive
def test_tc_cart_006_continue_shopping(cart_with_two_items, driver):
    inventory = cart_with_two_items.continue_shopping()

    assert "inventory.html" in driver.current_url
    assert inventory.get_page_title() == "Products"
    assert inventory.get_cart_count() == 2        # cart is kept


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_cart_007_proceed_to_checkout(cart_with_two_items, driver):
    checkout = cart_with_two_items.checkout()

    assert "checkout-step-one.html" in driver.current_url
    assert checkout.get_page_title() == "Checkout: Your Information"


@pytest.mark.regression
def test_tc_cart_008_cart_persists_after_refresh(cart_with_two_items):
    """Browser refresh() must not empty the cart (state kept in the session)."""
    cart_with_two_items.refresh()
    cart_with_two_items.wait_until_loaded()

    assert cart_with_two_items.get_item_count() == 2
    assert cart_with_two_items.wait_for_cart_count(2)
