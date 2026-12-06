"""Module 6b - Logout and access control (TC-ORD-004 .. TC-ORD-005)."""
import pytest

from config import config
from pages.login_page import LoginPage

pytestmark = [pytest.mark.logout, pytest.mark.order, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_ord_004_logout(inventory_page, driver):
    login_page = inventory_page.logout()

    assert driver.current_url.rstrip("/") == config.BASE_URL.rstrip("/")
    assert login_page.is_on_login_page()


@pytest.mark.negative
def test_tc_ord_005_access_inventory_after_logout(inventory_page, driver):
    """Unauthorized access: after logout, /inventory.html must be blocked."""
    inventory_page.logout()

    login_page = LoginPage(driver).open("inventory.html")

    assert login_page.is_on_login_page()
    assert "when you are logged in" in login_page.get_error_message()
    assert login_page.count(login_page.APP_LOGO) == 0     # no inventory header
