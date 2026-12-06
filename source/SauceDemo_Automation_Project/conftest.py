"""Shared Pytest fixtures and hooks.

* --browser / --headless command-line options (cross-browser testing)
* driver fixture: one fresh browser per test (setup + teardown) so every test
  starts from a clean state - no test depends on another test's leftovers
* state fixtures that put the application in the right state before a test
  (logged in, items in cart, on checkout, on overview)
* automatic screenshot on failure, unique per test / worker / timestamp,
  embedded into the pytest-html report when available
"""
import os
import sys

import pytest
from selenium import webdriver

# Make "from config import config" / "from pages..." work from any folder.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import config  # noqa: E402
from pages.login_page import LoginPage  # noqa: E402
from utilities.helpers import unique_screenshot_path  # noqa: E402


# --------------------------------------------------------------------------- #
# Command-line options                                                        #
# --------------------------------------------------------------------------- #
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.BROWSER,
                     choices=["chrome", "firefox", "edge"], help="Browser to run tests on")
    parser.addoption("--headless", action="store_true", default=config.HEADLESS,
                     help="Run the browser without a visible window")


# --------------------------------------------------------------------------- #
# Browser factory                                                             #
# --------------------------------------------------------------------------- #
def _chrome_like_options(options, headless):
    width, height = config.WINDOW_SIZE
    if headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={width},{height}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-notifications")
    # secret_sauce appears in public breach lists, so Chrome would pop up a
    # "Change your password" dialog that blocks clicks. Turn that off.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    options.add_argument("--disable-features=PasswordLeakDetection")
    return options


def create_driver(browser_name, headless):
    if browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(*config.WINDOW_SIZE)
    elif browser_name == "edge":
        driver = webdriver.Edge(options=_chrome_like_options(webdriver.EdgeOptions(), headless))
    else:
        options = _chrome_like_options(webdriver.ChromeOptions(), headless)
        if config.CHROME_BINARY:
            options.binary_location = config.CHROME_BINARY
        service = (webdriver.ChromeService(executable_path=config.CHROMEDRIVER_PATH)
                   if config.CHROMEDRIVER_PATH else webdriver.ChromeService())
        driver = webdriver.Chrome(options=options, service=service)
    # Implicit wait stays 0: the framework relies on explicit WebDriverWait only.
    # Mixing implicit and explicit waits causes unpredictable timeouts.
    driver.implicitly_wait(0)
    driver.set_page_load_timeout(60)
    return driver


# --------------------------------------------------------------------------- #
# Fixtures                                                                    #
# --------------------------------------------------------------------------- #
@pytest.fixture
def driver(request):
    """Setup: start browser. Teardown: always quit, even if the test failed."""
    browser = create_driver(request.config.getoption("--browser"),
                            request.config.getoption("--headless"))
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    """State: user is on the login page."""
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(login_page):
    """State: standard_user is logged in and on the Products page."""
    return login_page.login_as(config.USERNAME, config.PASSWORD)


@pytest.fixture
def cart_with_two_items(inventory_page):
    """State: Backpack + Bike Light are in the cart, user is on the cart page."""
    inventory_page.add_products(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    return inventory_page.go_to_cart()


@pytest.fixture
def checkout_page(cart_with_two_items):
    """State: user is on Checkout: Your Information with 2 items in the cart."""
    return cart_with_two_items.checkout()


@pytest.fixture
def overview_page(checkout_page):
    """State: valid customer info submitted, user is on Checkout: Overview."""
    c = config.CUSTOMER
    return checkout_page.continue_to_overview(c["first_name"], c["last_name"], c["postal_code"])


# --------------------------------------------------------------------------- #
# Screenshot on failure                                                       #
# --------------------------------------------------------------------------- #
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Capture on a failing test body or a failing fixture (setup).
    if report.when in ("setup", "call") and report.failed:
        driver = item.funcargs.get("driver")
        if driver is None:
            return
        path = unique_screenshot_path(config.SCREENSHOT_DIR, item.nodeid)
        try:
            driver.save_screenshot(path)
            report.sections.append(("screenshot", path))
        except Exception as err:  # browser may already be dead
            report.sections.append(("screenshot", f"could not capture: {err}"))
            return

        # Embed the screenshot in the pytest-html report (if the plugin is installed).
        try:
            import base64
            import pytest_html
            with open(path, "rb") as fh:
                image = base64.b64encode(fh.read()).decode()
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(image))
            report.extras = extras
        except ImportError:
            pass


def pytest_html_report_title(report):
    report.title = "SauceDemo Automated Test Report (Pytest + Selenium WebDriver)"
