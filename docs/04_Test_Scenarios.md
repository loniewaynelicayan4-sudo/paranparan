# Test Scenarios
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |

Total scenarios: **55**

## Login & Authentication (10)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-LOGIN-001 | Login using valid credentials | Positive / Smoke | Redirected to /inventory.html; page title 'Products' |
| TC-LOGIN-002 | Login using invalid username | Negative | Error 'Epic sadface: Username and password do not match any user in this service'; stays on login page |
| TC-LOGIN-003 | Login using invalid password | Negative | Error 'Epic sadface: Username and password do not match any user in this service' |
| TC-LOGIN-004 | Login with empty username | Negative / Boundary | Error 'Epic sadface: Username is required' |
| TC-LOGIN-005 | Login with empty password | Negative / Boundary | Error 'Epic sadface: Password is required' |
| TC-LOGIN-006 | Login with locked-out account | Negative | Error 'Epic sadface: Sorry, this user has been locked out.' |
| TC-LOGIN-007 | Login with both fields empty | Negative / Boundary | Error 'Epic sadface: Username is required' (username is validated first) |
| TC-LOGIN-008 | Dismiss the error message (X button) | Negative / UI | Error banner disappears |
| TC-LOGIN-009 | Login page UI elements | UI / Positive | Logo 'Swag Labs'; placeholders 'Username'/'Password'; password field masked (type=password); button 'Login'; tab title 'Swag Labs' |
| TC-LOGIN-010 | Username is case-sensitive | Negative / Boundary | Error 'Epic sadface: Username and password do not match any user in this service' |

## Special Accounts (4)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-ACC-001 | problem_user can log in | Positive / Exploratory | Inventory page with 6 products. Observation recorded: all 6 products show the same image (intentional anomaly) |
| TC-ACC-002 | performance_glitch_user can log in | Positive / Performance | Inventory loads (slowly) with 6 products |
| TC-ACC-003 | error_user can log in | Positive / Exploratory | Inventory page with 6 products |
| TC-ACC-004 | visual_user can log in | Positive / Exploratory | Inventory page with 6 products |

## Product Inventory (13)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-PROD-001 | Verify inventory page loading | Positive / Smoke | Title 'Products', product list visible, header logo 'Swag Labs' |
| TC-PROD-002 | Verify product count | Positive | Exactly 6 products are displayed |
| TC-PROD-003 | Verify product names | Positive / Data | All 6 names visible and match the catalogue |
| TC-PROD-004 | Verify product prices | Positive / Data | Every price is displayed and correct |
| TC-PROD-005 | Add one product to cart | Positive / Smoke | Cart badge shows 1; button changes to 'Remove' |
| TC-PROD-006 | Add multiple products | Positive | Cart badge shows 3 |
| TC-PROD-007 | Remove product from inventory page | Positive | Badge goes 2 -> 1; button returns to 'Add to cart' |
| TC-PROD-008 | Sort products A to Z | Positive | Names in ascending alphabetical order |
| TC-PROD-009 | Sort products Z to A | Positive | Names in reverse alphabetical order |
| TC-PROD-010 | Sort by price low to high | Positive | Prices in ascending order |
| TC-PROD-011 | Sort by price high to low | Positive | Prices in descending order |
| TC-PROD-012 | Verify product descriptions | Positive / UI | 6 descriptions, each non-empty |
| TC-PROD-013 | Product details page and browser Back | Positive / Navigation | Detail page shows 'Sauce Labs Fleece Jacket' $49.99; Back returns to /inventory.html |

## Shopping Cart (8)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-CART-001 | Open shopping cart | Positive / Smoke | Cart page /cart.html opens, title 'Your Cart' |
| TC-CART-002 | Verify selected products | Positive | Cart lists exactly Backpack and Bike Light |
| TC-CART-003 | Verify product price and quantity | Positive / Data | Prices match catalogue; quantity 1 for each |
| TC-CART-004 | Remove product from cart | Positive | Backpack removed; only Bike Light remains; badge 1 |
| TC-CART-005 | Remove all products | Boundary | Cart empty (0 items); badge hidden |
| TC-CART-006 | Continue shopping | Positive / Navigation | Returns to Products; badge still 2 |
| TC-CART-007 | Proceed to checkout | Positive / Smoke | Checkout: Your Information page opens |
| TC-CART-008 | Cart persists after page refresh | Regression | Cart still holds 2 items; badge 2 |

## Checkout Information (8)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-CHK-001 | Submit valid customer information | Positive / Smoke | Proceeds to Checkout: Overview |
| TC-CHK-002 | Submit empty first name | Negative / Boundary | Error 'Error: First Name is required' |
| TC-CHK-003 | Submit empty last name | Negative / Boundary | Error 'Error: Last Name is required' |
| TC-CHK-004 | Submit empty postal code | Negative / Boundary | Error 'Error: Postal Code is required' |
| TC-CHK-005 | Submit all fields empty | Negative / Boundary | Error 'Error: First Name is required' (first field validated first) |
| TC-CHK-006 | Enter numeric postal code | Positive | Input accepted; Overview opens |
| TC-CHK-007 | Cancel checkout information | Positive / Navigation | Returns to Cart with 2 items |
| TC-CHK-008 | Unusual and long input | Boundary | Input accepted; Overview opens |

## Checkout Overview (7)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-OVR-001 | Verify checkout item list | Positive / Data | Backpack $29.99 and Bike Light $9.99 listed |
| TC-OVR-002 | Verify item total | Positive / Data | Item total = $39.98 (= sum of item prices) |
| TC-OVR-003 | Verify tax calculation | Positive / Data | Tax = $3.20 (39.98 x 0.08 rounded) |
| TC-OVR-004 | Verify final total | Positive / Data | Total = $43.18 (= item total + tax) |
| TC-OVR-005 | Click Cancel | Positive / Navigation | Returns to Products; cart still has 2 items |
| TC-OVR-006 | Click Finish | Positive / Smoke | Checkout: Complete! page opens; order completed |
| TC-OVR-007 | Payment and shipping information | Positive / UI | 'Payment Information' and 'Shipping Information' labels with non-empty values |

## Order Completion & Logout (5)
| Test ID | Test Scenario | Type | Expected Result |
|---|---|---|---|
| TC-ORD-001 | Complete successful transaction (end-to-end) | Positive / Smoke / E2E | Checkout: Complete! displayed; cart badge cleared |
| TC-ORD-002 | Verify success message | Positive / UI | 'Thank you for your order!' visible; dispatch text and pony image shown |
| TC-ORD-003 | Click Back Home | Positive / Navigation | Returns to Products; cart empty |
| TC-ORD-004 | Logout from application | Positive / Smoke | Returns to login page (base URL) |
| TC-ORD-005 | Access inventory after logout | Negative / Security | Access denied: login page with "Epic sadface: You can only access '/inventory.html' when you are logged in." |
