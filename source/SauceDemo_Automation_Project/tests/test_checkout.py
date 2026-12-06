"""Module 4 - Checkout Information (TC-CHK-001 .. TC-CHK-008)."""
import pytest

from config import config
from pages.overview_page import OverviewPage

pytestmark = [pytest.mark.checkout, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_chk_001_valid_customer_information(checkout_page, driver):
    c = config.CUSTOMER
    overview = checkout_page.continue_to_overview(c["first_name"], c["last_name"], c["postal_code"])

    assert "checkout-step-two.html" in driver.current_url
    assert overview.get_page_title() == "Checkout: Overview"


REQUIRED_FIELD_CASES = [
    pytest.param("", "Dela Cruz", "1000", config.MSG_FIRST_NAME_REQUIRED, id="TC-CHK-002-empty-first-name"),
    pytest.param("Juan", "", "1000", config.MSG_LAST_NAME_REQUIRED, id="TC-CHK-003-empty-last-name"),
    pytest.param("Juan", "Dela Cruz", "", config.MSG_POSTAL_CODE_REQUIRED, id="TC-CHK-004-empty-postal-code"),
    pytest.param("", "", "", config.MSG_FIRST_NAME_REQUIRED, id="TC-CHK-005-all-fields-empty"),
]


@pytest.mark.negative
@pytest.mark.boundary
@pytest.mark.parametrize("first,last,postal,expected_error", REQUIRED_FIELD_CASES)
def test_tc_chk_required_fields(checkout_page, driver, first, last, postal, expected_error):
    checkout_page.fill_information(first, last, postal)
    checkout_page.click_continue()

    assert checkout_page.get_error_message() == expected_error
    assert "checkout-step-one.html" in driver.current_url


@pytest.mark.positive
def test_tc_chk_006_numeric_postal_code(checkout_page, driver):
    checkout_page.continue_to_overview("Juan", "Dela Cruz", "12345")
    assert "checkout-step-two.html" in driver.current_url


@pytest.mark.positive
def test_tc_chk_007_cancel_returns_to_cart(checkout_page, driver):
    cart = checkout_page.cancel()

    assert "cart.html" in driver.current_url
    assert cart.get_item_count() == 2


@pytest.mark.boundary
def test_tc_chk_008_unusual_and_long_input_accepted(checkout_page, driver):
    """Boundary: special characters, a 100-char last name, alphanumeric postal."""
    checkout_page.fill_information("Ñoño-O'Brien Jr.", "X" * 100, "A1B-2C3")
    checkout_page.click_continue()

    OverviewPage(driver).wait_until_loaded()
    assert "checkout-step-two.html" in driver.current_url
