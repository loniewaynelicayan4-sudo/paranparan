# Test Case Documentation
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |

Total: **55 test cases** (minimum required: 50). Format follows the instructor's template.

### TC-LOGIN-001 – Login using valid credentials
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-001 |
| Module | Login |
| Test Scenario | Login using valid credentials |
| Test Type | Positive / Smoke |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | standard_user / secret_sauce |
| Test Steps | 1. Enter username<br>2. Enter password<br>3. Click Login |
| Expected Result | Redirected to /inventory.html; page title 'Products' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_001_valid_credentials |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-002 – Login using invalid username
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-002 |
| Module | Login |
| Test Scenario | Login using invalid username |
| Test Type | Negative |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | invalid_user / secret_sauce |
| Test Steps | 1. Enter invalid username<br>2. Enter valid password<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Username and password do not match any user in this service'; stays on login page |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-002-invalid-username] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-003 – Login using invalid password
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-003 |
| Module | Login |
| Test Scenario | Login using invalid password |
| Test Type | Negative |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | standard_user / wrong_password |
| Test Steps | 1. Enter valid username<br>2. Enter wrong password<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Username and password do not match any user in this service' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-003-invalid-password] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-004 – Login with empty username
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-004 |
| Module | Login |
| Test Scenario | Login with empty username |
| Test Type | Negative / Boundary |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | (blank) / secret_sauce |
| Test Steps | 1. Leave username blank<br>2. Enter password<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Username is required' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-004-empty-username] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-005 – Login with empty password
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-005 |
| Module | Login |
| Test Scenario | Login with empty password |
| Test Type | Negative / Boundary |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | standard_user / (blank) |
| Test Steps | 1. Enter username<br>2. Leave password blank<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Password is required' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-005-empty-password] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-006 – Login with locked-out account
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-006 |
| Module | Login |
| Test Scenario | Login with locked-out account |
| Test Type | Negative |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | locked_out_user / secret_sauce |
| Test Steps | 1. Enter locked_out_user<br>2. Enter password<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Sorry, this user has been locked out.' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-006-locked-out-user] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-007 – Login with both fields empty
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-007 |
| Module | Login |
| Test Scenario | Login with both fields empty |
| Test Type | Negative / Boundary |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | (blank) / (blank) |
| Test Steps | 1. Leave both fields blank<br>2. Click Login |
| Expected Result | Error 'Epic sadface: Username is required' (username is validated first) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-007-both-fields-empty] |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-008 – Dismiss the error message (X button)
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-008 |
| Module | Login |
| Test Scenario | Dismiss the error message (X button) |
| Test Type | Negative / UI |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | (blank) / (blank) |
| Test Steps | 1. Click Login with empty fields<br>2. Verify error shown<br>3. Click the X on the error banner |
| Expected Result | Error banner disappears |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_008_close_error_message |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-009 – Login page UI elements
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-009 |
| Module | Login |
| Test Scenario | Login page UI elements |
| Test Type | UI / Positive |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | N/A |
| Test Steps | 1. Open login page<br>2. Inspect logo, fields, placeholders, button |
| Expected Result | Logo 'Swag Labs'; placeholders 'Username'/'Password'; password field masked (type=password); button 'Login'; tab title 'Swag Labs' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_009_login_page_ui_elements |
| Remarks | Screenshot captured automatically on failure |

### TC-LOGIN-010 – Username is case-sensitive
| Field | Description |
|---|---|
| Test Case ID | TC-LOGIN-010 |
| Module | Login |
| Test Scenario | Username is case-sensitive |
| Test Type | Negative / Boundary |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | STANDARD_USER / secret_sauce |
| Test Steps | 1. Enter username in uppercase<br>2. Enter password<br>3. Click Login |
| Expected Result | Error 'Epic sadface: Username and password do not match any user in this service' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_login.py::test_tc_login_negative[TC-LOGIN-010-username-case-sensitive] |
| Remarks | Screenshot captured automatically on failure |

### TC-ACC-001 – problem_user can log in
| Field | Description |
|---|---|
| Test Case ID | TC-ACC-001 |
| Module | Login (special accounts) |
| Test Scenario | problem_user can log in |
| Test Type | Positive / Exploratory |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | problem_user / secret_sauce |
| Test Steps | 1. Log in as problem_user<br>2. Verify inventory<br>3. Record image observation |
| Expected Result | Inventory page with 6 products. Observation recorded: all 6 products show the same image (intentional anomaly) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_accounts.py::test_tc_acc_special_account_login[TC-ACC-001-problem_user] |
| Remarks | Screenshot captured automatically on failure |

### TC-ACC-002 – performance_glitch_user can log in
| Field | Description |
|---|---|
| Test Case ID | TC-ACC-002 |
| Module | Login (special accounts) |
| Test Scenario | performance_glitch_user can log in |
| Test Type | Positive / Performance |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | performance_glitch_user / secret_sauce |
| Test Steps | 1. Log in as performance_glitch_user<br>2. Wait (explicit wait up to 30 s)<br>3. Verify inventory |
| Expected Result | Inventory loads (slowly) with 6 products |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_accounts.py::test_tc_acc_special_account_login[TC-ACC-002-performance_glitch_user] |
| Remarks | Screenshot captured automatically on failure |

### TC-ACC-003 – error_user can log in
| Field | Description |
|---|---|
| Test Case ID | TC-ACC-003 |
| Module | Login (special accounts) |
| Test Scenario | error_user can log in |
| Test Type | Positive / Exploratory |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | error_user / secret_sauce |
| Test Steps | 1. Log in as error_user<br>2. Verify inventory |
| Expected Result | Inventory page with 6 products |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_accounts.py::test_tc_acc_special_account_login[TC-ACC-003-error_user] |
| Remarks | Screenshot captured automatically on failure |

### TC-ACC-004 – visual_user can log in
| Field | Description |
|---|---|
| Test Case ID | TC-ACC-004 |
| Module | Login (special accounts) |
| Test Scenario | visual_user can log in |
| Test Type | Positive / Exploratory |
| Preconditions | Browser open; user is on the login page (https://www.saucedemo.com/) |
| Test Data | visual_user / secret_sauce |
| Test Steps | 1. Log in as visual_user<br>2. Verify inventory |
| Expected Result | Inventory page with 6 products |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_accounts.py::test_tc_acc_special_account_login[TC-ACC-004-visual_user] |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-001 – Verify inventory page loading
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-001 |
| Module | Inventory |
| Test Scenario | Verify inventory page loading |
| Test Type | Positive / Smoke |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | standard_user / secret_sauce |
| Test Steps | 1. Log in<br>2. Observe page |
| Expected Result | Title 'Products', product list visible, header logo 'Swag Labs' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_001_inventory_page_loads |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-002 – Verify product count
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-002 |
| Module | Inventory |
| Test Scenario | Verify product count |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Expected count: 6 |
| Test Steps | 1. Count product cards |
| Expected Result | Exactly 6 products are displayed |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_002_product_count |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-003 – Verify product names
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-003 |
| Module | Inventory |
| Test Scenario | Verify product names |
| Test Type | Positive / Data |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | 6 expected product names |
| Test Steps | 1. Read all product names<br>2. Compare with expected list |
| Expected Result | All 6 names visible and match the catalogue |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_003_product_names_visible |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-004 – Verify product prices
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-004 |
| Module | Inventory |
| Test Scenario | Verify product prices |
| Test Type | Positive / Data |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Backpack 29.99, Bike Light 9.99, Bolt T-Shirt 15.99, Fleece Jacket 49.99, Onesie 7.99, Red T-Shirt 15.99 |
| Test Steps | 1. For each product locate its price (XPath)<br>2. Compare |
| Expected Result | Every price is displayed and correct |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_004_product_prices_displayed |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-005 – Add one product to cart
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-005 |
| Module | Inventory |
| Test Scenario | Add one product to cart |
| Test Type | Positive / Smoke |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sauce Labs Backpack |
| Test Steps | 1. Click 'Add to cart' on Backpack |
| Expected Result | Cart badge shows 1; button changes to 'Remove' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_005_add_one_product |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-006 – Add multiple products
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-006 |
| Module | Inventory |
| Test Scenario | Add multiple products |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Backpack, Bike Light, Onesie |
| Test Steps | 1. Add 3 products |
| Expected Result | Cart badge shows 3 |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_006_add_multiple_products |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-007 – Remove product from inventory page
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-007 |
| Module | Inventory |
| Test Scenario | Remove product from inventory page |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Backpack, Bike Light |
| Test Steps | 1. Add 2 products<br>2. Click 'Remove' on Backpack |
| Expected Result | Badge goes 2 -> 1; button returns to 'Add to cart' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_007_remove_product_from_inventory |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-008 – Sort products A to Z
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-008 |
| Module | Inventory |
| Test Scenario | Sort products A to Z |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sort option: az |
| Test Steps | 1. Select 'Name (A to Z)' |
| Expected Result | Names in ascending alphabetical order |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_sorting[TC-PROD-008-sort-A-to-Z] |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-009 – Sort products Z to A
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-009 |
| Module | Inventory |
| Test Scenario | Sort products Z to A |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sort option: za |
| Test Steps | 1. Select 'Name (Z to A)' |
| Expected Result | Names in reverse alphabetical order |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_sorting[TC-PROD-009-sort-Z-to-A] |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-010 – Sort by price low to high
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-010 |
| Module | Inventory |
| Test Scenario | Sort by price low to high |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sort option: lohi |
| Test Steps | 1. Select 'Price (low to high)' |
| Expected Result | Prices in ascending order |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_sorting[TC-PROD-010-sort-price-low-to-high] |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-011 – Sort by price high to low
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-011 |
| Module | Inventory |
| Test Scenario | Sort by price high to low |
| Test Type | Positive |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sort option: hilo |
| Test Steps | 1. Select 'Price (high to low)' |
| Expected Result | Prices in descending order |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_sorting[TC-PROD-011-sort-price-high-to-low] |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-012 – Verify product descriptions
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-012 |
| Module | Inventory |
| Test Scenario | Verify product descriptions |
| Test Type | Positive / UI |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | N/A |
| Test Steps | 1. Read all descriptions |
| Expected Result | 6 descriptions, each non-empty |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_012_product_descriptions |
| Remarks | Screenshot captured automatically on failure |

### TC-PROD-013 – Product details page and browser Back
| Field | Description |
|---|---|
| Test Case ID | TC-PROD-013 |
| Module | Inventory |
| Test Scenario | Product details page and browser Back |
| Test Type | Positive / Navigation |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | Sauce Labs Fleece Jacket |
| Test Steps | 1. Click product name<br>2. Verify name and price<br>3. Press browser Back |
| Expected Result | Detail page shows 'Sauce Labs Fleece Jacket' $49.99; Back returns to /inventory.html |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_inventory.py::test_tc_prod_013_product_details_and_browser_back |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-001 – Open shopping cart
| Field | Description |
|---|---|
| Test Case ID | TC-CART-001 |
| Module | Cart |
| Test Scenario | Open shopping cart |
| Test Type | Positive / Smoke |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | N/A |
| Test Steps | 1. Click the cart icon |
| Expected Result | Cart page /cart.html opens, title 'Your Cart' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_001_open_shopping_cart |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-002 – Verify selected products
| Field | Description |
|---|---|
| Test Case ID | TC-CART-002 |
| Module | Cart |
| Test Scenario | Verify selected products |
| Test Type | Positive |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | Backpack, Bike Light |
| Test Steps | 1. Read item names in cart |
| Expected Result | Cart lists exactly Backpack and Bike Light |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_002_selected_products_listed |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-003 – Verify product price and quantity
| Field | Description |
|---|---|
| Test Case ID | TC-CART-003 |
| Module | Cart |
| Test Scenario | Verify product price and quantity |
| Test Type | Positive / Data |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | Backpack 29.99, Bike Light 9.99 |
| Test Steps | 1. Read prices and QTY |
| Expected Result | Prices match catalogue; quantity 1 for each |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_003_product_prices_and_quantities |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-004 – Remove product from cart
| Field | Description |
|---|---|
| Test Case ID | TC-CART-004 |
| Module | Cart |
| Test Scenario | Remove product from cart |
| Test Type | Positive |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | Backpack |
| Test Steps | 1. Click 'Remove' on Backpack |
| Expected Result | Backpack removed; only Bike Light remains; badge 1 |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_004_remove_product_from_cart |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-005 – Remove all products
| Field | Description |
|---|---|
| Test Case ID | TC-CART-005 |
| Module | Cart |
| Test Scenario | Remove all products |
| Test Type | Boundary |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | Backpack, Bike Light |
| Test Steps | 1. Remove Backpack<br>2. Remove Bike Light |
| Expected Result | Cart empty (0 items); badge hidden |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_005_remove_all_products |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-006 – Continue shopping
| Field | Description |
|---|---|
| Test Case ID | TC-CART-006 |
| Module | Cart |
| Test Scenario | Continue shopping |
| Test Type | Positive / Navigation |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | N/A |
| Test Steps | 1. Click 'Continue Shopping' |
| Expected Result | Returns to Products; badge still 2 |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_006_continue_shopping |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-007 – Proceed to checkout
| Field | Description |
|---|---|
| Test Case ID | TC-CART-007 |
| Module | Cart |
| Test Scenario | Proceed to checkout |
| Test Type | Positive / Smoke |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | N/A |
| Test Steps | 1. Click 'Checkout' |
| Expected Result | Checkout: Your Information page opens |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_007_proceed_to_checkout |
| Remarks | Screenshot captured automatically on failure |

### TC-CART-008 – Cart persists after page refresh
| Field | Description |
|---|---|
| Test Case ID | TC-CART-008 |
| Module | Cart |
| Test Scenario | Cart persists after page refresh |
| Test Type | Regression |
| Preconditions | standard_user logged in; Sauce Labs Backpack and Sauce Labs Bike Light added; user is on the Cart page |
| Test Data | N/A |
| Test Steps | 1. Press browser Refresh |
| Expected Result | Cart still holds 2 items; badge 2 |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_cart.py::test_tc_cart_008_cart_persists_after_refresh |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-001 – Submit valid customer information
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-001 |
| Module | Checkout |
| Test Scenario | Submit valid customer information |
| Test Type | Positive / Smoke |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | Juan / Dela Cruz / 1000 |
| Test Steps | 1. Enter first name, last name, postal code<br>2. Click Continue |
| Expected Result | Proceeds to Checkout: Overview |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_001_valid_customer_information |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-002 – Submit empty first name
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-002 |
| Module | Checkout |
| Test Scenario | Submit empty first name |
| Test Type | Negative / Boundary |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | (blank) / Dela Cruz / 1000 |
| Test Steps | 1. Leave first name blank<br>2. Fill others<br>3. Continue |
| Expected Result | Error 'Error: First Name is required' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_required_fields[TC-CHK-002-empty-first-name] |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-003 – Submit empty last name
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-003 |
| Module | Checkout |
| Test Scenario | Submit empty last name |
| Test Type | Negative / Boundary |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | Juan / (blank) / 1000 |
| Test Steps | 1. Leave last name blank<br>2. Fill others<br>3. Continue |
| Expected Result | Error 'Error: Last Name is required' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_required_fields[TC-CHK-003-empty-last-name] |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-004 – Submit empty postal code
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-004 |
| Module | Checkout |
| Test Scenario | Submit empty postal code |
| Test Type | Negative / Boundary |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | Juan / Dela Cruz / (blank) |
| Test Steps | 1. Leave postal code blank<br>2. Fill others<br>3. Continue |
| Expected Result | Error 'Error: Postal Code is required' |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_required_fields[TC-CHK-004-empty-postal-code] |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-005 – Submit all fields empty
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-005 |
| Module | Checkout |
| Test Scenario | Submit all fields empty |
| Test Type | Negative / Boundary |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | (blank) x3 |
| Test Steps | 1. Leave all blank<br>2. Continue |
| Expected Result | Error 'Error: First Name is required' (first field validated first) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_required_fields[TC-CHK-005-all-fields-empty] |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-006 – Enter numeric postal code
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-006 |
| Module | Checkout |
| Test Scenario | Enter numeric postal code |
| Test Type | Positive |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | Juan / Dela Cruz / 12345 |
| Test Steps | 1. Fill all fields with numeric postal code<br>2. Continue |
| Expected Result | Input accepted; Overview opens |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_006_numeric_postal_code |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-007 – Cancel checkout information
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-007 |
| Module | Checkout |
| Test Scenario | Cancel checkout information |
| Test Type | Positive / Navigation |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | N/A |
| Test Steps | 1. Click Cancel |
| Expected Result | Returns to Cart with 2 items |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_007_cancel_returns_to_cart |
| Remarks | Screenshot captured automatically on failure |

### TC-CHK-008 – Unusual and long input
| Field | Description |
|---|---|
| Test Case ID | TC-CHK-008 |
| Module | Checkout |
| Test Scenario | Unusual and long input |
| Test Type | Boundary |
| Preconditions | standard_user logged in; 2 items in cart; user is on Checkout: Your Information |
| Test Data | Ñoño-O'Brien Jr. / 'X'x100 / A1B-2C3 |
| Test Steps | 1. Enter special-character name, 100-char last name, alphanumeric postal<br>2. Continue |
| Expected Result | Input accepted; Overview opens |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_checkout.py::test_tc_chk_008_unusual_and_long_input_accepted |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-001 – Verify checkout item list
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-001 |
| Module | Overview |
| Test Scenario | Verify checkout item list |
| Test Type | Positive / Data |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | Backpack, Bike Light |
| Test Steps | 1. Read items and prices |
| Expected Result | Backpack $29.99 and Bike Light $9.99 listed |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_001_checkout_item_list |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-002 – Verify item total
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-002 |
| Module | Overview |
| Test Scenario | Verify item total |
| Test Type | Positive / Data |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | 29.99 + 9.99 |
| Test Steps | 1. Read 'Item total' |
| Expected Result | Item total = $39.98 (= sum of item prices) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_002_item_total |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-003 – Verify tax calculation
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-003 |
| Module | Overview |
| Test Scenario | Verify tax calculation |
| Test Type | Positive / Data |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | Tax rate 8% |
| Test Steps | 1. Read 'Tax'<br>2. Compare to 8% of item total |
| Expected Result | Tax = $3.20 (39.98 x 0.08 rounded) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_003_tax_calculation |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-004 – Verify final total
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-004 |
| Module | Overview |
| Test Scenario | Verify final total |
| Test Type | Positive / Data |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | 39.98 + 3.20 |
| Test Steps | 1. Read 'Total' |
| Expected Result | Total = $43.18 (= item total + tax) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_004_final_total |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-005 – Click Cancel
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-005 |
| Module | Overview |
| Test Scenario | Click Cancel |
| Test Type | Positive / Navigation |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | N/A |
| Test Steps | 1. Click Cancel |
| Expected Result | Returns to Products; cart still has 2 items |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_005_cancel_returns_to_inventory |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-006 – Click Finish
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-006 |
| Module | Overview |
| Test Scenario | Click Finish |
| Test Type | Positive / Smoke |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | N/A |
| Test Steps | 1. Click Finish |
| Expected Result | Checkout: Complete! page opens; order completed |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_006_finish_completes_order |
| Remarks | Screenshot captured automatically on failure |

### TC-OVR-007 – Payment and shipping information
| Field | Description |
|---|---|
| Test Case ID | TC-OVR-007 |
| Module | Overview |
| Test Scenario | Payment and shipping information |
| Test Type | Positive / UI |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | N/A |
| Test Steps | 1. Read Payment and Shipping sections |
| Expected Result | 'Payment Information' and 'Shipping Information' labels with non-empty values |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_overview.py::test_tc_ovr_007_payment_and_shipping_information |
| Remarks | Screenshot captured automatically on failure |

### TC-ORD-001 – Complete successful transaction (end-to-end)
| Field | Description |
|---|---|
| Test Case ID | TC-ORD-001 |
| Module | Order |
| Test Scenario | Complete successful transaction (end-to-end) |
| Test Type | Positive / Smoke / E2E |
| Preconditions | standard_user logged in; Backpack ($29.99) + Bike Light ($9.99) in cart; valid info submitted; user is on Checkout: Overview |
| Test Data | standard_user / secret_sauce |
| Test Steps | 1. Log in<br>2. Add 2 items<br>3. Cart > Checkout<br>4. Enter info > Continue<br>5. Finish |
| Expected Result | Checkout: Complete! displayed; cart badge cleared |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_order.py::test_tc_ord_001_complete_successful_transaction |
| Remarks | Screenshot captured automatically on failure |

### TC-ORD-002 – Verify success message
| Field | Description |
|---|---|
| Test Case ID | TC-ORD-002 |
| Module | Order |
| Test Scenario | Verify success message |
| Test Type | Positive / UI |
| Preconditions | A full purchase has just been finished; user is on Checkout: Complete! |
| Test Data | N/A |
| Test Steps | 1. Read confirmation header and text |
| Expected Result | 'Thank you for your order!' visible; dispatch text and pony image shown |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_order.py::test_tc_ord_002_success_message |
| Remarks | Screenshot captured automatically on failure |

### TC-ORD-003 – Click Back Home
| Field | Description |
|---|---|
| Test Case ID | TC-ORD-003 |
| Module | Order |
| Test Scenario | Click Back Home |
| Test Type | Positive / Navigation |
| Preconditions | A full purchase has just been finished; user is on Checkout: Complete! |
| Test Data | N/A |
| Test Steps | 1. Click 'Back Home' |
| Expected Result | Returns to Products; cart empty |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_order.py::test_tc_ord_003_back_home |
| Remarks | Screenshot captured automatically on failure |

### TC-ORD-004 – Logout from application
| Field | Description |
|---|---|
| Test Case ID | TC-ORD-004 |
| Module | Logout |
| Test Scenario | Logout from application |
| Test Type | Positive / Smoke |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | N/A |
| Test Steps | 1. Open burger menu<br>2. Click Logout |
| Expected Result | Returns to login page (base URL) |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_logout.py::test_tc_ord_004_logout |
| Remarks | Screenshot captured automatically on failure |

### TC-ORD-005 – Access inventory after logout
| Field | Description |
|---|---|
| Test Case ID | TC-ORD-005 |
| Module | Logout |
| Test Scenario | Access inventory after logout |
| Test Type | Negative / Security |
| Preconditions | standard_user is logged in and on the Products page |
| Test Data | URL: /inventory.html |
| Test Steps | 1. Logout<br>2. Type /inventory.html in address bar |
| Expected Result | Access denied: login page with "Epic sadface: You can only access '/inventory.html' when you are logged in." |
| Actual Result | As expected |
| Status | PASS |
| Automated Script | test_logout.py::test_tc_ord_005_access_inventory_after_logout |
| Remarks | Screenshot captured automatically on failure |
