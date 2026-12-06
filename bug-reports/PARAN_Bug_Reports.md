# Defect / Bug Reports
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


> **Important.** SauceDemo's special accounts misbehave **on purpose**, so that testers can practise finding defects. The issues below were observed by actually running the application. They are written up in the standard defect template, but they are classified as *intentional demo anomalies*, not as production defects. **No defects were found in the standard_user flows**: all 55 automated tests passed.
>
> **Application defect vs. automation failure.** A failed Selenium test does not automatically mean the application has a bug. Before logging a defect, every failure is re-run and checked manually. Failures caused by the script (a wrong locator, a timing issue, a network outage) are fixed in the code and are **not** logged as bugs.

## Defect Summary
| Bug ID | Module | Title | Severity | Priority | Status |
|---|---|---|---|---|---|
| BUG-001 | Inventory (problem_user) | All products show the same image | Medium | Medium | Open (intentional demo anomaly) |
| BUG-002 | Inventory (problem_user) | Sorting Z to A does not reorder products | High | Medium | Open (intentional demo anomaly) |
| BUG-003 | Inventory (problem_user) | Add to cart does nothing for some products | High | High | Open (intentional demo anomaly) |
| BUG-004 | Checkout (problem_user) | Typing in Last Name overwrites First Name | Critical | High | Open (intentional demo anomaly) |
| BUG-005 | Checkout (error_user) | Last Name cannot be entered, yet validation lets the user continue | High | High | Open (intentional demo anomaly) |
| BUG-006 | Overview (error_user) | Finish button does not complete the order | Critical | High | Open (intentional demo anomaly) |
| BUG-007 | Inventory (error_user) | Sorting and some Add-to-cart actions fail | Medium | Medium | Open (intentional demo anomaly) |
| BUG-008 | Login (performance_glitch_user) | Login is about 5 seconds slower than for other users | Medium | Low | Open (intentional demo anomaly) |

## BUG-001 – All products show the same image
| Field | Description |
|---|---|
| Bug ID | BUG-001 |
| Module | Inventory (problem_user) |
| Bug Title | All products show the same image |
| Severity | Medium |
| Priority | Medium |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as problem_user / secret_sauce<br>2. Look at the product images on the Products page |
| Expected Result | Each product shows its own picture |
| Actual Result | All 6 products show one identical image (1 distinct image out of 6) |
| Evidence | TC-ACC-001 console output: '[problem_user] distinct product images: 1 of 6' + screenshot |
| Status | Open (intentional demo anomaly) |

## BUG-002 – Sorting Z to A does not reorder products
| Field | Description |
|---|---|
| Bug ID | BUG-002 |
| Module | Inventory (problem_user) |
| Bug Title | Sorting Z to A does not reorder products |
| Severity | High |
| Priority | Medium |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as problem_user<br>2. Choose 'Name (Z to A)' in the sort dropdown |
| Expected Result | First product = 'Test.allTheThings() T-Shirt (Red)' |
| Actual Result | List stays in A-Z order; first product is still 'Sauce Labs Backpack' |
| Evidence | Screenshot of sorted list |
| Status | Open (intentional demo anomaly) |

## BUG-003 – Add to cart does nothing for some products
| Field | Description |
|---|---|
| Bug ID | BUG-003 |
| Module | Inventory (problem_user) |
| Bug Title | Add to cart does nothing for some products |
| Severity | High |
| Priority | High |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as problem_user<br>2. Click 'Add to cart' for Sauce Labs Bolt T-Shirt and Sauce Labs Fleece Jacket |
| Expected Result | Button changes to 'Remove' and badge increases |
| Actual Result | Button does not change; badge does not increase (only the Backpack is added) |
| Evidence | Screenshot: badge = 1 after 3 clicks |
| Status | Open (intentional demo anomaly) |

## BUG-004 – Typing in Last Name overwrites First Name
| Field | Description |
|---|---|
| Bug ID | BUG-004 |
| Module | Checkout (problem_user) |
| Bug Title | Typing in Last Name overwrites First Name |
| Severity | Critical |
| Priority | High |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as problem_user, add an item, go to Checkout<br>2. Type 'Juan' in First Name, 'Cruz' in Last Name, '1000' in Postal Code<br>3. Click Continue |
| Expected Result | First Name = Juan, Last Name = Cruz; user proceeds to Overview |
| Actual Result | First Name becomes 'Cruz', Last Name stays empty; 'Error: Last Name is required'. User cannot complete a purchase |
| Evidence | Screenshot of checkout form |
| Status | Open (intentional demo anomaly) |

## BUG-005 – Last Name cannot be entered, yet validation lets the user continue
| Field | Description |
|---|---|
| Bug ID | BUG-005 |
| Module | Checkout (error_user) |
| Bug Title | Last Name cannot be entered, yet validation lets the user continue |
| Severity | High |
| Priority | High |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as error_user, add an item, go to Checkout<br>2. Fill all three fields<br>3. Click Continue |
| Expected Result | Last Name keeps the typed value; an empty Last Name should block Continue |
| Actual Result | Last Name stays empty, but the user still reaches Checkout: Overview (required-field validation bypassed) |
| Evidence | Screenshot of empty Last Name + Overview page |
| Status | Open (intentional demo anomaly) |

## BUG-006 – Finish button does not complete the order
| Field | Description |
|---|---|
| Bug ID | BUG-006 |
| Module | Overview (error_user) |
| Bug Title | Finish button does not complete the order |
| Severity | Critical |
| Priority | High |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as error_user and reach Checkout: Overview<br>2. Click Finish |
| Expected Result | Checkout: Complete! page is shown |
| Actual Result | User stays on checkout-step-two.html; the order is never completed |
| Evidence | Screenshot + browser console error |
| Status | Open (intentional demo anomaly) |

## BUG-007 – Sorting and some Add-to-cart actions fail
| Field | Description |
|---|---|
| Bug ID | BUG-007 |
| Module | Inventory (error_user) |
| Bug Title | Sorting and some Add-to-cart actions fail |
| Severity | Medium |
| Priority | Medium |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as error_user<br>2. Sort Z to A<br>3. Add Bolt T-Shirt and Fleece Jacket |
| Expected Result | List sorted; both items added |
| Actual Result | List not sorted (an error alert is raised); the items are not added |
| Evidence | Screenshot |
| Status | Open (intentional demo anomaly) |

## BUG-008 – Login is about 5 seconds slower than for other users
| Field | Description |
|---|---|
| Bug ID | BUG-008 |
| Module | Login (performance_glitch_user) |
| Bug Title | Login is about 5 seconds slower than for other users |
| Severity | Medium |
| Priority | Low |
| Environment | Chrome (latest), Windows/Linux, https://www.saucedemo.com/ |
| Steps to Reproduce | 1. Log in as performance_glitch_user<br>2. Measure the time until the Products page appears |
| Expected Result | Products page within about 1 second, like standard_user |
| Actual Result | Products page takes about 5.1 s to appear (standard_user: about 0.1 s) |
| Evidence | Timing log; TC-ACC-002 needs a 30 s explicit wait |
| Status | Open (intentional demo anomaly) |

## Severity / Priority Definitions
| Level | Severity (impact) | Priority (urgency to fix) |
|---|---|---|
| Critical | Blocks a core business flow (cannot buy) | – |
| High | Major feature broken; no workaround | Fix in the next build |
| Medium | Feature partly broken; a workaround exists | Fix in an upcoming release |
| Low | Cosmetic or minor | Fix when time allows |
