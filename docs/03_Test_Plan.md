# Test Plan
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Test Plan Identifier
TP-SAUCEDEMO-001 (version 1.0)

## 2. Introduction
This plan describes the scope, approach, resources and schedule for testing SauceDemo with an automated Python, Pytest and Selenium WebDriver framework.

## 3. Objectives
* Verify that all six modules work as specified in the SRS.
* Detect and document defects and anomalies, with screenshots or logs as evidence.
* Deliver a repeatable regression suite of at least 50 automated test cases (55 delivered).

## 4. Scope
**In scope:** Login and authentication, Product inventory (listing, names, prices, descriptions, sorting, add/remove, details), Shopping cart, Checkout information, Checkout overview (totals and tax), Order completion, Logout and access control, and the special test accounts.

**Out of scope:** Real payment processing, back-end APIs and databases, load or stress testing, the external "About" link (saucelabs.com), and mobile native apps.

## 5. Test Approach / Types of Testing
| Type | How it is applied |
|---|---|
| Functional | Every feature in the SRS is checked against its expected result |
| Positive | Valid inputs and successful transactions (e.g. TC-LOGIN-001, TC-ORD-001) |
| Negative | Invalid inputs and unauthorized actions (TC-LOGIN-002-007, TC-CHK-002-005, TC-ORD-005) |
| Boundary value | Empty fields, case sensitivity, 100-character input, special characters, empty cart (TC-LOGIN-004/005/007/010, TC-CHK-002-005/008, TC-CART-005) |
| UI | Labels, placeholders, masked password, buttons, images (TC-LOGIN-009, TC-PROD-001/012, TC-OVR-007, TC-ORD-002) |
| Data validation | Prices, quantities, subtotal, 8% tax, total (TC-PROD-004, TC-CART-003, TC-OVR-001-004) |
| Navigation | back(), refresh(), Continue Shopping, Cancel, Back Home (TC-PROD-013, TC-CART-006/008, TC-CHK-007, TC-OVR-005, TC-ORD-003) |
| Regression | The whole suite is re-run after every change (`pytest -m regression`) |
| Smoke | Critical path subset (`pytest -m smoke`) |
| Cross-browser | `pytest --browser chrome / firefox / edge` |
| Exception | Timeouts, missing elements and intercepted clicks are handled in BasePage |
| Exploratory | Special accounts: observations recorded (see Bug Reports) |

## 6. Test Environment and Resources
| Item | Detail |
|---|---|
| Hardware | Laptop/PC, 8 GB RAM, internet connection |
| OS | Windows 10/11 (also runs on macOS / Linux) |
| Browser | Google Chrome (latest); Firefox and Edge optional |
| Language / tools | Python 3.x, Selenium 4, Pytest, pytest-html, pytest-xdist, pytest-rerunfailures |
| IDE / VCS | VS Code, Git, GitHub |
| Test data | Public SauceDemo accounts (password `secret_sauce`), customer Juan / Dela Cruz / 1000 |
| Human resources | 1 tester (the student): planner, automation engineer, executor, reporter |

## 7. Entry Criteria
* SauceDemo is reachable at https://www.saucedemo.com/.
* Python, Chrome and the requirements are installed.
* Test cases have been reviewed.

## 8. Exit Criteria
* All 55 test cases have been executed and the HTML report has been generated.
* Pass rate ≥ 95% for standard_user flows, with every failure investigated and explained.
* All defects are logged with severity, priority and evidence.

## 9. Suspension / Resumption Criteria
Testing is suspended if the site is down or the network fails (all tests error at setup). It resumes when the site responds again; then the full suite is re-run.

## 10. Deliverables
SRS, Test Plan, Test Scenarios, Test Cases (55), Test Scripts (source code), HTML Execution Report, Bug Reports, Test Summary Report, User Manual, Technical Documentation and Presentation.

## 11. Schedule
| # | Activity | Duration | Output |
|---|---|---|---|
| 1 | Requirement analysis and SRS | Day 1 | SRS |
| 2 | Test planning | Day 1–2 | Test Plan |
| 3 | Scenario and test case design | Day 2–3 | Scenarios, 55 test cases |
| 4 | Framework setup (POM, config, fixtures) | Day 3–4 | Source code |
| 5 | Script development per module | Day 4–7 | test_*.py |
| 6 | Execution, reporting and screenshots | Day 8 | HTML report |
| 7 | Defect analysis and bug reports | Day 8–9 | Bug reports |
| 8 | Summary report, manuals and presentation | Day 9–10 | Final documents |
| 9 | Final regression run and submission | Day 10 | ZIP and GitHub link |

## 12. Risks and Mitigation
| Risk | Mitigation |
|---|---|
| Site downtime or slow network | Explicit waits; `--reruns 1`; re-run later |
| ChromeDriver/Chrome version mismatch | Selenium Manager downloads the matching driver automatically |
| UI or locator changes | Locators kept in page classes only (POM) |
| Flaky timing | No `time.sleep`; WebDriverWait plus click retry on intercepted clicks |
| Chrome "change password" popup | Disabled through Chrome preferences in conftest |
| Mistaking special-account quirks for defects | They are documented as observations, not automatically as defects |
