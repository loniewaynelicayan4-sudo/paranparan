# Software Requirements Specification (SRS)
**System Under Test:** SauceDemo (Swag Labs) – https://www.saucedemo.com/

| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Introduction
### 1.1 Purpose
This document defines the functional and non-functional requirements of SauceDemo that this project verifies. Each requirement is traced to one or more automated test cases (see Section 5).
### 1.2 Scope
Login and authentication, product inventory, shopping cart, checkout information, checkout overview, order completion and logout.
### 1.3 Definitions
| Term | Meaning |
|---|---|
| SUT | System Under Test (SauceDemo) |
| POM | Page Object Model: one class per page holding its locators and actions |
| Badge | The red number on the cart icon |
| Item total | Sum of the prices of the items in the cart |

## 2. Overall Description
### 2.1 Users / Test Accounts (password for all: `secret_sauce`)
| Username | Expected behaviour |
|---|---|
| standard_user | Normal shopping functionality |
| locked_out_user | Login is rejected |
| problem_user | Used to investigate application anomalies |
| performance_glitch_user | Used to observe performance-related behaviour |
| error_user | Used to investigate application errors |
| visual_user | Used to investigate visual inconsistencies |

### 2.2 Operating Environment
A web browser (Chrome, Firefox or Edge) with an internet connection.

### 2.3 Assumptions and Constraints
* SauceDemo is a public demo site. Data is not saved on a server; the cart is kept in browser storage.
* The special accounts behave unusually **on purpose**. Their quirks are recorded as observations, not automatically as defects.

## 3. Functional Requirements
| ID | Module | Requirement |
|---|---|---|
| FR-01 | Login | The system shall allow a registered user to log in with a valid username and password and redirect to the Products page. |
| FR-02 | Login | The system shall reject invalid username/password combinations with the message 'Username and password do not match any user in this service'. |
| FR-03 | Login | The system shall require a username ('Username is required') and a password ('Password is required'). |
| FR-04 | Login | The system shall block locked accounts with 'Sorry, this user has been locked out.' |
| FR-05 | Login | The system shall let the user dismiss an error message with the X button. |
| FR-06 | Inventory | The system shall display 6 products, each with image, name, description, price and an Add to cart button. |
| FR-07 | Inventory | The system shall sort products by Name (A–Z, Z–A) and Price (low–high, high–low). |
| FR-08 | Inventory | The system shall add or remove a product from the inventory page and update the cart badge immediately. |
| FR-09 | Inventory | The system shall show a product detail page with name, description and price, and a Back to products button. |
| FR-10 | Cart | The system shall list the selected products with quantity and price, and allow removal. |
| FR-11 | Cart | The system shall provide Continue Shopping and Checkout buttons. |
| FR-12 | Cart | The cart shall persist across navigation and page refresh during the session. |
| FR-13 | Checkout | The system shall require First Name, Last Name and Postal Code, and show a specific error for the first missing field. |
| FR-14 | Checkout | The system shall allow the user to cancel checkout and return to the cart. |
| FR-15 | Overview | The system shall show the items, Item total (sum of prices), Tax (8% of item total) and Total (item total + tax). |
| FR-16 | Overview | The system shall show payment and shipping information and provide Cancel and Finish. |
| FR-17 | Order | On Finish the system shall show 'Thank you for your order!' and empty the cart. |
| FR-18 | Order | The system shall provide a Back Home button that returns to Products. |
| FR-19 | Logout | The system shall let the user log out from the side menu and return to the login page. |
| FR-20 | Security | After logout, protected pages (e.g. /inventory.html, /cart.html) shall not be accessible without logging in. |

## 4. Non-Functional Requirements
| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Performance | Pages shall load and respond within 10 seconds (30 seconds allowed for performance_glitch_user). |
| NFR-02 | Usability | Fields shall have placeholders, and the password shall be masked. |
| NFR-03 | Reliability | Repeated runs of the same test shall give the same result (no flaky behaviour). |
| NFR-04 | Compatibility | The application shall work on Chrome, Firefox and Edge (latest versions). |
| NFR-05 | Security | Passwords shall not be displayed, and the session shall be required for protected pages. |
| NFR-06 | Maintainability (framework) | Locators shall be kept in page classes only, so one UI change requires one code change. |
| NFR-07 | Portability (framework) | The test suite shall run on Windows, macOS and Linux with `pip install -r requirements.txt`. |

## 5. Requirements Traceability Matrix
| Requirement | Test cases |
|---|---|
| FR-01 | TC-LOGIN-001, TC-ACC-001-004 |
| FR-02 | TC-LOGIN-002, TC-LOGIN-003, TC-LOGIN-010 |
| FR-03 | TC-LOGIN-004, TC-LOGIN-005, TC-LOGIN-007 |
| FR-04 | TC-LOGIN-006 |
| FR-05 | TC-LOGIN-008 |
| FR-06 | TC-PROD-001-004, TC-PROD-012 |
| FR-07 | TC-PROD-008-011 |
| FR-08 | TC-PROD-005-007 |
| FR-09 | TC-PROD-013 |
| FR-10 | TC-CART-001-005 |
| FR-11 | TC-CART-006, TC-CART-007 |
| FR-12 | TC-CART-006, TC-CART-008 |
| FR-13 | TC-CHK-001-006, TC-CHK-008 |
| FR-14 | TC-CHK-007 |
| FR-15 | TC-OVR-001-004 |
| FR-16 | TC-OVR-005-007 |
| FR-17 | TC-OVR-006, TC-ORD-001, TC-ORD-002 |
| FR-18 | TC-ORD-003 |
| FR-19 | TC-ORD-004 |
| FR-20 | TC-ORD-005 |
| NFR-01 | TC-ACC-002 (explicit wait up to 30 s) |
| NFR-02 | TC-LOGIN-009 |
| NFR-04 | All tests, run with `--browser firefox` / `--browser edge` |
| NFR-06 / 07 | Framework design (see Technical Documentation) |
