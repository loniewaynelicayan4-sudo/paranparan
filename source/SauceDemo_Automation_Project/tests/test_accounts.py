"""Special SauceDemo accounts (TC-ACC-001 .. TC-ACC-004).

These accounts intentionally behave unusually (wrong images, slow responses,
errors on some actions, visual glitches). The guideline says NOT to assume all
accounts behave the same, and NOT to auto-classify their quirks as defects.
So these tests only assert the documented, stable behaviour - the account can
log in and reach the inventory - and record the observations as evidence.
"""
import pytest

from config import config

pytestmark = [pytest.mark.accounts, pytest.mark.regression, pytest.mark.positive]

SPECIAL_ACCOUNTS = [
    pytest.param(config.PROBLEM_USER, id="TC-ACC-001-problem_user"),
    pytest.param(config.PERFORMANCE_GLITCH_USER, id="TC-ACC-002-performance_glitch_user"),
    pytest.param(config.ERROR_USER, id="TC-ACC-003-error_user"),
    pytest.param(config.VISUAL_USER, id="TC-ACC-004-visual_user"),
]


@pytest.mark.parametrize("username", SPECIAL_ACCOUNTS)
def test_tc_acc_special_account_login(login_page, driver, username):
    # performance_glitch_user is slow on purpose -> longer explicit wait.
    inventory = login_page.login_as(username, config.PASSWORD, timeout=config.SLOW_USER_WAIT)

    assert "inventory.html" in driver.current_url
    assert inventory.get_page_title() == "Products"
    assert inventory.get_product_count() == config.EXPECTED_PRODUCT_COUNT

    # Observation only (printed into the report with -s / captured output):
    images = inventory.get_image_sources()
    print(f"[{username}] distinct product images: {len(set(images))} of {len(images)}")
