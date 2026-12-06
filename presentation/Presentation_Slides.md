---
title: "Automated Testing of SauceDemo"
subtitle: "Python - Pytest - Selenium WebDriver - Page Object Model"
author: "PARAN – BSIT-3B – IT-TESTQUA31"
---

# Purpose and Objectives
- Automate testing of the SauceDemo e-commerce site from login to logout
- Apply POM, fixtures, parametrization, explicit waits and HTML reporting
- Find, document and analyze defects
- **55 automated test cases** (requirement: 50)

# The Application: SauceDemo (Swag Labs)
- Login → Products → Cart → Checkout info → Overview → Complete → Logout
- 6 test accounts: standard, locked_out, problem, performance_glitch, error, visual
- Shared password: secret_sauce

# Framework Architecture
- tests/ → **what** to check (assertions only)
- pages/ → **how** to interact (POM, locators and actions)
- BasePage → explicit waits, safe click/type, exception handling
- conftest.py → browser fixture, state fixtures, screenshot hook
- config/ and utilities/ → data, settings and helpers

# Page Object Model Demo
- LoginPage, InventoryPage, CartPage, CheckoutPage, OverviewPage, CompletePage
- A test reads like a story: `inventory.add_to_cart(...)` → `go_to_cart()` → `checkout()`
- One UI change means one code change

# Test Coverage
| Module | Tests |
|---|---|
| Login & Authentication | 10 |
| Special Accounts | 4 |
| Product Inventory | 13 |
| Shopping Cart | 8 |
| Checkout Information | 8 |
| Checkout Overview | 7 |
| Order Completion & Logout | 5 |
| **Total** | **55** |

# Positive and Negative Login Testing
- Positive: standard_user → /inventory.html, title "Products"
- Negative (parametrized, each with its own expected message): invalid user, wrong password, empty fields, locked out, case-sensitive username
- Live demo: `pytest tests/test_login.py -v`

# Product, Cart and Checkout Automation
- Sorting A–Z, Z–A, price low–high, high–low
- Badge count, remove, continue shopping, refresh persistence
- Required-field validation; totals: $39.98 + 8% tax $3.20 = **$43.18**
- Live demo: `pytest -m smoke -v`

# Reporting and Screenshots
- `pytest --html=reports/test_report.html --self-contained-html`
- Failure screenshots are unique per test, worker and timestamp, and work in parallel
- Live demo: open the HTML report

# Results
- **55/55 passed, 100% pass rate**
- Parallel run with `-n 4`: about 35 s
- 8 anomalies found with the special accounts

# Defects Found
- problem_user: identical images, broken Z–A sort, Add to cart fails, Last Name overwrites First Name
- error_user: Last Name not saved but validation bypassed; Finish does nothing
- performance_glitch_user: login about 5 s
- Classified as intentional demo anomalies, **not** script failures

# Recommendations
- Fix the checkout form binding and validation first
- Add server-side validation
- Run the smoke suite in CI on every commit, regression nightly
- Next: API, visual-regression and accessibility tests

# Thank You – Q&A
