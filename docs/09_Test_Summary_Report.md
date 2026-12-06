# Test Summary Report
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Summary
55 automated test cases were designed, implemented and executed against SauceDemo. They cover all six required modules plus the four special accounts. **All 55 passed (100%)** for the normal user flows. Eight anomalies were found and documented through the special accounts (problem_user, error_user, performance_glitch_user). These are intentional demo defects.

## 2. Coverage
| Module | Tests | Positive | Negative / Boundary |
|---|---|---|---|
| Login & Authentication | 10 | 2 | 8 |
| Special Accounts | 4 | 4 | 0 |
| Product Inventory | 13 | 13 | 0 |
| Shopping Cart | 8 | 6 | 1 |
| Checkout Information | 8 | 3 | 5 |
| Checkout Overview | 7 | 7 | 0 |
| Order Completion & Logout | 5 | 4 | 1 |

## 3. Results
| Metric | Value |
|---|---|
| Total executed | 55 |
| Passed / Failed / Skipped | 55 / 0 / 0 |
| Pass rate | 100% |
| Defects / anomalies logged | 8 (2 Critical, 4 High, 2 Medium severity), all on special accounts |
| Parallel run (`-n 4`) | 55 passed, about 35 s |

## 4. Key Findings
1. The core purchase flow for standard_user (login, then products, cart, checkout, overview, finish and logout) works correctly.
2. Validation messages are correct and specific for login and checkout.
3. Totals are calculated correctly. Example: item total $39.98 + 8% tax $3.20 = $43.18.
4. Access control works. After logout, /inventory.html redirects to login with "You can only access '/inventory.html' when you are logged in."
5. problem_user: identical images, broken sorting, some Add-to-cart buttons not working, and the Last Name field overwriting First Name (checkout is blocked).
6. error_user: the checkout Last Name field cannot be filled, yet validation is bypassed, and Finish does not complete the order.
7. performance_glitch_user: login takes about 5 s, compared with about 0.1 s for standard_user.

## 5. Recommendations
1. Fix the input binding on the checkout form (BUG-004, BUG-005) first: it blocks revenue.
2. Make the Finish action fail visibly, with a message, instead of silently (BUG-006).
3. Add server-side validation so that required fields cannot be bypassed.
4. Investigate the login latency (BUG-008) and set a performance budget (for example, under 2 s).
5. Keep this suite in CI (GitHub Actions) and run `pytest -m smoke` on every commit and the full regression suite nightly.
6. Future work: API tests, visual-regression tests for visual_user, and accessibility tests.

## 6. Conclusion
The framework meets every mandatory requirement: POM, fixtures, parametrization, explicit waits, exception handling, failure screenshots, HTML reporting, and 55 or more test cases. The application is functionally sound for normal users, and all observed anomalies are documented with evidence.
