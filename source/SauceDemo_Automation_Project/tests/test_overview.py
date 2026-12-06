"""Module 5 - Checkout Overview (TC-OVR-001 .. TC-OVR-007).

Fixture `overview_page` puts Backpack ($29.99) + Bike Light ($9.99) in the cart
and submits valid customer info, so every test starts on the overview page.
"""
import pytest

from config import config
from utilities.helpers import round_money

pytestmark = [pytest.mark.overview, pytest.mark.regression]

EXPECTED_ITEMS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


@pytest.mark.positive
def test_tc_ovr_001_checkout_item_list(overview_page):
    assert overview_page.get_item_names() == EXPECTED_ITEMS
    assert overview_page.get_item_prices() == [config.PRODUCTS[n] for n in EXPECTED_ITEMS]


@pytest.mark.positive
def test_tc_ovr_002_item_total(overview_page):
    expected = round_money(sum(config.PRODUCTS[n] for n in EXPECTED_ITEMS))   # 39.98
    assert overview_page.get_subtotal() == expected
    assert overview_page.get_subtotal() == round_money(sum(overview_page.get_item_prices()))


@pytest.mark.positive
def test_tc_ovr_003_tax_calculation(overview_page):
    expected_tax = round_money(overview_page.get_subtotal() * config.TAX_RATE)  # 3.20
    assert overview_page.get_tax() == pytest.approx(expected_tax, abs=0.01)


@pytest.mark.positive
def test_tc_ovr_004_final_total(overview_page):
    expected_total = round_money(overview_page.get_subtotal() + overview_page.get_tax())
    assert overview_page.get_total() == expected_total                      # 43.18


@pytest.mark.positive
def test_tc_ovr_005_cancel_returns_to_inventory(overview_page, driver):
    inventory = overview_page.cancel()

    assert "inventory.html" in driver.current_url
    assert inventory.get_cart_count() == 2      # cancel does not empty the cart


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_ovr_006_finish_completes_order(overview_page, driver):
    complete = overview_page.finish()

    assert "checkout-complete.html" in driver.current_url
    assert complete.get_page_title() == "Checkout: Complete!"


@pytest.mark.positive
def test_tc_ovr_007_payment_and_shipping_information(overview_page):
    pay_label, pay_value = overview_page.get_payment_info()
    ship_label, ship_value = overview_page.get_shipping_info()

    assert "Payment Information" in pay_label and pay_value
    assert "Shipping Information" in ship_label and ship_value
