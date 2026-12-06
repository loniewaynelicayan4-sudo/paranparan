# Test Execution Report
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


> Replace the numbers and dates below with **your own run**: `pytest --html=reports/test_report.html --self-contained-html`. Attach the generated `test_report.html` (saved in test-reports/). The guideline requires the report to show actual execution results.

## 1. Execution Details
| Item | Value |
|---|---|
| Build / URL | https://www.saucedemo.com/ |
| Execution date | [date of your run] |
| Browser | Google Chrome [version] |
| OS | [Windows 11] |
| Command | `pytest --html=reports/test_report.html --self-contained-html` |
| Duration | [e.g. ~2 min sequential / ~35 s with `-n 4`] |

## 2. Results by Module
| Module | Executed | Passed | Failed | Skipped | Pass rate |
|---|---|---|---|---|---|
| Login & Authentication | 10 | 10 | 0 | 0 | 100% |
| Special Accounts | 4 | 4 | 0 | 0 | 100% |
| Product Inventory | 13 | 13 | 0 | 0 | 100% |
| Shopping Cart | 8 | 8 | 0 | 0 | 100% |
| Checkout Information | 8 | 8 | 0 | 0 | 100% |
| Checkout Overview | 7 | 7 | 0 | 0 | 100% |
| Order Completion & Logout | 5 | 5 | 0 | 0 | 100% |
| **TOTAL** | 55 | 55 | 0 | 0 | 100% |


## 3. Overall Result
| Test Result | Number |
|---|---|
| Total Test Cases | 55 |
| Passed | 55 |
| Failed | 0 |
| Skipped | 0 |
| Pass Rate | 100% |

**Formula:** Pass Rate = Passed Tests ÷ Executed Tests × 100 = 55 ÷ (55 + 0) × 100 = **100%**. Skipped tests are excluded from the denominator.

## 4. Detailed Results
| Test ID | Scenario | Status |
|---|---|---|
| TC-LOGIN-001 | Login using valid credentials | PASS |
| TC-LOGIN-002 | Login using invalid username | PASS |
| TC-LOGIN-003 | Login using invalid password | PASS |
| TC-LOGIN-004 | Login with empty username | PASS |
| TC-LOGIN-005 | Login with empty password | PASS |
| TC-LOGIN-006 | Login with locked-out account | PASS |
| TC-LOGIN-007 | Login with both fields empty | PASS |
| TC-LOGIN-008 | Dismiss the error message (X button) | PASS |
| TC-LOGIN-009 | Login page UI elements | PASS |
| TC-LOGIN-010 | Username is case-sensitive | PASS |
| TC-ACC-001 | problem_user can log in | PASS |
| TC-ACC-002 | performance_glitch_user can log in | PASS |
| TC-ACC-003 | error_user can log in | PASS |
| TC-ACC-004 | visual_user can log in | PASS |
| TC-PROD-001 | Verify inventory page loading | PASS |
| TC-PROD-002 | Verify product count | PASS |
| TC-PROD-003 | Verify product names | PASS |
| TC-PROD-004 | Verify product prices | PASS |
| TC-PROD-005 | Add one product to cart | PASS |
| TC-PROD-006 | Add multiple products | PASS |
| TC-PROD-007 | Remove product from inventory page | PASS |
| TC-PROD-008 | Sort products A to Z | PASS |
| TC-PROD-009 | Sort products Z to A | PASS |
| TC-PROD-010 | Sort by price low to high | PASS |
| TC-PROD-011 | Sort by price high to low | PASS |
| TC-PROD-012 | Verify product descriptions | PASS |
| TC-PROD-013 | Product details page and browser Back | PASS |
| TC-CART-001 | Open shopping cart | PASS |
| TC-CART-002 | Verify selected products | PASS |
| TC-CART-003 | Verify product price and quantity | PASS |
| TC-CART-004 | Remove product from cart | PASS |
| TC-CART-005 | Remove all products | PASS |
| TC-CART-006 | Continue shopping | PASS |
| TC-CART-007 | Proceed to checkout | PASS |
| TC-CART-008 | Cart persists after page refresh | PASS |
| TC-CHK-001 | Submit valid customer information | PASS |
| TC-CHK-002 | Submit empty first name | PASS |
| TC-CHK-003 | Submit empty last name | PASS |
| TC-CHK-004 | Submit empty postal code | PASS |
| TC-CHK-005 | Submit all fields empty | PASS |
| TC-CHK-006 | Enter numeric postal code | PASS |
| TC-CHK-007 | Cancel checkout information | PASS |
| TC-CHK-008 | Unusual and long input | PASS |
| TC-OVR-001 | Verify checkout item list | PASS |
| TC-OVR-002 | Verify item total | PASS |
| TC-OVR-003 | Verify tax calculation | PASS |
| TC-OVR-004 | Verify final total | PASS |
| TC-OVR-005 | Click Cancel | PASS |
| TC-OVR-006 | Click Finish | PASS |
| TC-OVR-007 | Payment and shipping information | PASS |
| TC-ORD-001 | Complete successful transaction (end-to-end) | PASS |
| TC-ORD-002 | Verify success message | PASS |
| TC-ORD-003 | Click Back Home | PASS |
| TC-ORD-004 | Logout from application | PASS |
| TC-ORD-005 | Access inventory after logout | PASS |

## 5. Failed / Skipped Test Analysis
None in the final run. If a test fails in your run, record it here in this format: Test ID - error message - screenshot file - root cause (application defect, or script/environment issue) - action taken.

## 6. Evidence
* `test-reports/test_report.html`: the self-contained pytest-html report
* `screenshots/`: failure screenshots (named `<test>_<worker>_<timestamp>.png`), plus manual screenshots of the key pages
