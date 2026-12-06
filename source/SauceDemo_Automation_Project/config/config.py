"""Central configuration for the SauceDemo automation framework.

Every value that could change between machines or runs lives here, so the
page objects and tests never hard-code URLs, credentials or timeouts.
Values can be overridden with environment variables (useful for CI).
"""
import os

# --- Application under test -------------------------------------------------
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")

# --- Default (happy-path) credentials ----------------------------------------
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

# --- Publicly provided SauceDemo test accounts --------------------------------
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PERFORMANCE_GLITCH_USER = "performance_glitch_user"
ERROR_USER = "error_user"
VISUAL_USER = "visual_user"

# --- Browser settings ---------------------------------------------------------
BROWSER = os.getenv("BROWSER", "chrome")            # chrome | firefox | edge
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
WINDOW_SIZE = (1920, 1080)

# Optional: path to a specific chromedriver. Leave empty to let Selenium
# Manager download the matching driver automatically (recommended).
CHROMEDRIVER_PATH = os.getenv("CHROMEDRIVER_PATH", "")
CHROME_BINARY = os.getenv("CHROME_BINARY", "")

# --- Synchronisation (explicit waits only - no time.sleep) --------------------
EXPLICIT_WAIT = 10          # seconds, normal pages
SLOW_USER_WAIT = 30         # seconds, performance_glitch_user is deliberately slow

# --- Folders ------------------------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(PROJECT_ROOT, "screenshots")
REPORT_DIR = os.path.join(PROJECT_ROOT, "reports")

# --- Test data ----------------------------------------------------------------
# Expected product catalogue (name -> price) as published on SauceDemo.
PRODUCTS = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}
EXPECTED_PRODUCT_COUNT = len(PRODUCTS)
TAX_RATE = 0.08             # SauceDemo charges 8 % tax on the item total

CUSTOMER = {"first_name": "Juan", "last_name": "Dela Cruz", "postal_code": "1000"}

# --- Expected messages -------------------------------------------------------
MSG_USERNAME_REQUIRED = "Epic sadface: Username is required"
MSG_PASSWORD_REQUIRED = "Epic sadface: Password is required"
MSG_NO_MATCH = "Epic sadface: Username and password do not match any user in this service"
MSG_LOCKED_OUT = "Epic sadface: Sorry, this user has been locked out."
MSG_FIRST_NAME_REQUIRED = "Error: First Name is required"
MSG_LAST_NAME_REQUIRED = "Error: Last Name is required"
MSG_POSTAL_CODE_REQUIRED = "Error: Postal Code is required"
MSG_ORDER_COMPLETE = "Thank you for your order!"
