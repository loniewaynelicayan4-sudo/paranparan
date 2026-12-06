"""Module 6a - Order Completion (TC-ORD-001 .. TC-ORD-003)."""
import pytest

from config import config

pytestmark = [pytest.mark.order, pytest.mark.regression]


@pytest.fixture
def complete_page(overview_page):
    """State: a full purchase has just been finished."""
    return overview_page.finish()


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_ord_001_complete_successful_transaction(complete_page, driver):
    """End-to-end: login > add > cart > checkout > overview > finish."""
    assert "checkout-complete.html" in driver.current_url
    assert complete_page.get_page_title() == "Checkout: Complete!"
    assert complete_page.wait_for_cart_count(0)          # cart emptied after order


@pytest.mark.positive
def test_tc_ord_002_success_message(complete_page):
    assert complete_page.get_header() == config.MSG_ORDER_COMPLETE
    assert "dispatched" in complete_page.get_message()
    assert complete_page.is_pony_image_displayed()


@pytest.mark.positive
def test_tc_ord_003_back_home(complete_page, driver):
    inventory = complete_page.back_home()

    assert "inventory.html" in driver.current_url
    assert inventory.get_page_title() == "Products"
    assert inventory.get_cart_count() == 0
