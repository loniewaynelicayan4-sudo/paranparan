# Technical Documentation – Framework Architecture
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Architecture
```
            +------------------+
 pytest --> | tests/test_*.py  |  WHAT to test (assertions only)
            +--------+---------+
                     | uses fixtures from conftest.py
            +--------v---------+
            | pages/*.py (POM) |  HOW to interact (locators + actions)
            +--------+---------+
                     | inherits
            +--------v---------+
            | BasePage         |  waits, click/type, exceptions, header/menu
            +--------+---------+
                     | Selenium WebDriver (Chrome / Firefox / Edge)
            +--------v---------+
            |   saucedemo.com  |
            +------------------+
 config/config.py: data and settings  -  utilities/helpers.py: shared functions
```

## 2. Components
| Component | Description |
|---|---|
| config/config.py | URL, credentials, accounts, browser, timeouts, product catalogue, tax rate, expected messages. Values can be overridden with environment variables. |
| pages/base_page.py | Parent class. `find`, `find_all`, `click` (with retry), `type`, `get_text`, `is_visible`, `is_not_present`, `wait_for_url_contains`, `refresh`, `go_back`, `get_cart_count`, `go_to_cart`, `logout`. |
| pages/login_page.py | LoginPage: `open`, `login`, `login_as`, `get_error_message`, `close_error` |
| pages/inventory_page.py | InventoryPage: names, prices, XPath price lookup, add/remove, `sort_by`, product details |
| pages/cart_page.py | CartPage: items, prices, quantities, remove, continue shopping, checkout |
| pages/checkout_page.py | CheckoutPage: fill info, continue, cancel, error |
| pages/overview_page.py | OverviewPage (subtotal, tax, total, payment/shipping info, cancel, finish) and CompletePage |
| conftest.py | `--browser` / `--headless` options, `driver` fixture (setup/teardown), state fixtures, screenshot hook |
| utilities/helpers.py | `parse_price`, `round_money` (half-up), `product_slug`, `unique_screenshot_path` |
| pytest.ini | test paths, naming rules, `-v -ra`, markers |

## 3. How each required concept is implemented
| # | Concept | Where / how |
|---|---|---|
| 1 | WebDriver initialization | `conftest.create_driver()`: Chrome (or Firefox/Edge) with options, window 1920×1080, password popup disabled |
| 2 | Locators | **ID** `user-name`, **NAME** `password`, **XPath** `//input[@id='login-button']` and the product-price lookup, **CSS** `[data-test='error']`, **CLASS_NAME** `app_logo` |
| 3 | Navigation | `driver.get()` in `BasePage.open`, `back()` in TC-PROD-013, `refresh()` in TC-CART-008 |
| 4 | Element interaction | `click()` and `send_keys()` in `BasePage.click/type`; `Select` for the sort dropdown |
| 5 | Assertions | Every test asserts URL, titles, texts, counts, prices or messages, each with an explicit expected value |
| 6 | Explicit waits | `WebDriverWait` + `expected_conditions` (visibility, clickable, url_contains, text_to_be_present, invisibility). Implicit wait = 0; no `time.sleep` anywhere |
| 7 | Fixtures | `driver` (setup/teardown with yield), plus chained state fixtures `login_page` > `inventory_page` > `cart_with_two_items` > `checkout_page` > `overview_page` > `complete_page` |
| 8 | Parametrization | 7 login negatives, 4 special accounts, 4 sort options, 4 checkout required-field cases, each with its own explicit expected result and a readable ID |
| 9 | Page Object Model | 7 page classes; tests contain no locators |
| 10 | Exception handling | `TimeoutException` turned into True/False in `is_visible`; `ElementClickInterceptedException` and `StaleElementReferenceException` retried in `click`, with a JS-click fallback; screenshot errors caught |
| 11 | Screenshot capture | `pytest_runtest_makereport` hook: on setup/call failure, saves `<nodeid>_<xdist-worker>_<timestamp>.png` (unique and parallel-safe) and embeds it in the HTML report |
| 12 | HTML reporting | pytest-html with `--self-contained-html` and a custom report title |

## 4. Test Independence
Each test gets a **fresh browser** (function-scoped fixture). It reaches the state it needs through fixtures, so tests can run in any order and in parallel (`pytest -n 4`). This handles the guideline's note about state-dependent scenarios.

## 5. Why explicit waits only
Mixing implicit and explicit waits makes timeouts unpredictable. Selenium can wait for implicit + explicit time on every lookup. So the implicit wait is set to 0, and every synchronization point waits for a specific condition.

## 6. Extending the framework
1. Add a locator and a method to the relevant page class.
2. Add the test data or expected message to `config.py`.
3. Write `test_tc_<module>_<nnn>_<name>` in the right test file, using an existing state fixture.
4. Tag it with markers and run `pytest -m <marker>`.
