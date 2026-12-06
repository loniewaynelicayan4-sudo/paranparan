"""Module 1 - Login and Authentication (TC-LOGIN-001 .. TC-LOGIN-010)."""
import pytest

from config import config
from pages.inventory_page import InventoryPage

pytestmark = [pytest.mark.login, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_login_001_valid_credentials(login_page, driver):
    """Valid login redirects to the inventory page."""
    login_page.login(config.USERNAME, config.PASSWORD)
    inventory = InventoryPage(driver).wait_until_loaded()

    assert "inventory.html" in driver.current_url
    assert inventory.get_page_title() == "Products"


# Negative scenarios: every row has its OWN explicit expected message
# (per the instructor note - non-successful logins are not all the same result).
NEGATIVE_LOGIN_DATA = [
    pytest.param("invalid_user", config.PASSWORD, config.MSG_NO_MATCH, id="TC-LOGIN-002-invalid-username"),
    pytest.param(config.USERNAME, "wrong_password", config.MSG_NO_MATCH, id="TC-LOGIN-003-invalid-password"),
    pytest.param("", config.PASSWORD, config.MSG_USERNAME_REQUIRED, id="TC-LOGIN-004-empty-username"),
    pytest.param(config.USERNAME, "", config.MSG_PASSWORD_REQUIRED, id="TC-LOGIN-005-empty-password"),
    pytest.param(config.LOCKED_OUT_USER, config.PASSWORD, config.MSG_LOCKED_OUT, id="TC-LOGIN-006-locked-out-user"),
    pytest.param("", "", config.MSG_USERNAME_REQUIRED, id="TC-LOGIN-007-both-fields-empty"),
    pytest.param("STANDARD_USER", config.PASSWORD, config.MSG_NO_MATCH, id="TC-LOGIN-010-username-case-sensitive"),
]


@pytest.mark.negative
@pytest.mark.parametrize("username,password,expected_error", NEGATIVE_LOGIN_DATA)
def test_tc_login_negative(login_page, driver, username, password, expected_error):
    """Invalid logins stay on the login page and show the exact error."""
    login_page.login(username, password)

    assert login_page.get_error_message() == expected_error
    assert "inventory.html" not in driver.current_url
    assert login_page.is_on_login_page()


@pytest.mark.negative
def test_tc_login_008_close_error_message(login_page):
    """The X button on the error banner dismisses the error."""
    login_page.login("", "")
    assert login_page.is_error_displayed()

    login_page.close_error()

    assert login_page.is_not_present(login_page.ERROR_MESSAGE)


@pytest.mark.positive
def test_tc_login_009_login_page_ui_elements(login_page):
    """UI test: fields, placeholders, masked password and Login button."""
    assert login_page.get_text(login_page.LOGIN_LOGO) == "Swag Labs"
    assert login_page.get_attribute(login_page.USERNAME, "placeholder") == "Username"
    assert login_page.get_attribute(login_page.PASSWORD, "placeholder") == "Password"
    assert login_page.get_attribute(login_page.PASSWORD, "type") == "password"
    assert login_page.get_attribute(login_page.LOGIN_BUTTON, "value") == "Login"
    assert login_page.driver.title == "Swag Labs"
