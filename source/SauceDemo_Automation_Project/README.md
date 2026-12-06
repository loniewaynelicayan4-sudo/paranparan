# SauceDemo Automation Project

**Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application**

IT-TESTQUA31 - Testing & Quality Assurance - Final Project (Individual)
Student: PARAN - BSIT-3B
Target application: https://www.saucedemo.com/ (Swag Labs)

---

## 1. What this project does

An automated test framework that checks the SauceDemo shop from login to logout.
It contains **55 automated test cases** across 6 application modules plus the special test accounts.
It uses the **Page Object Model (POM)**, **Pytest fixtures**, **parametrization**, **explicit waits (WebDriverWait)**, **automatic screenshots on failure** and **HTML reporting**.

| Module | Test file | Test IDs | Count |
|---|---|---|---|
| 1. Login & Authentication | `tests/test_login.py` | TC-LOGIN-001-010 | 10 |
| Special accounts | `tests/test_accounts.py` | TC-ACC-001-004 | 4 |
| 2. Product Inventory | `tests/test_inventory.py` | TC-PROD-001-013 | 13 |
| 3. Shopping Cart | `tests/test_cart.py` | TC-CART-001-008 | 8 |
| 4. Checkout Information | `tests/test_checkout.py` | TC-CHK-001-008 | 8 |
| 5. Checkout Overview | `tests/test_overview.py` | TC-OVR-001-007 | 7 |
| 6. Order Completion | `tests/test_order.py` | TC-ORD-001-003 | 3 |
| 6. Logout & Access Control | `tests/test_logout.py` | TC-ORD-004-005 | 2 |
| **Total** | | | **55** |

## 2. Requirements

* Python 3.9 or newer (`python --version`)
* Google Chrome (latest). Firefox / Edge are optional, for cross-browser runs.
* Internet connection (the site under test is online)
* VS Code (recommended) and Git

You do **not** need to download ChromeDriver by hand. Selenium 4 includes *Selenium Manager*, which downloads the matching driver automatically the first time you run the tests.

## 3. Installation

```bash
cd SauceDemo_Automation_Project
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
pip install -r requirements.txt
```

## 4. Running the tests

| Goal | Command |
|---|---|
| Run all 55 tests | `pytest` |
| One module | `pytest tests/test_login.py` |
| One test | `pytest tests/test_login.py::test_tc_login_001_valid_credentials` |
| By marker | `pytest -m smoke` - `pytest -m negative` - `pytest -m "cart or checkout"` |
| HTML report | `pytest --html=reports/test_report.html --self-contained-html` |
| Detailed terminal summary | `pytest -v -ra` |
| No browser window (headless) | `pytest --headless` |
| Firefox / Edge | `pytest --browser firefox` - `pytest --browser edge` |
| Parallel (4 browsers) | `pytest -n 4` |
| Rerun flaky network failures | `pytest --reruns 1 --reruns-delay 2` |
| Show printed observations | `pytest -s tests/test_accounts.py` |

Markers: `smoke`, `regression`, `positive`, `negative`, `boundary`, `login`, `accounts`, `inventory`, `cart`, `checkout`, `overview`, `order`, `logout`.

## 5. Project structure

```
SauceDemo_Automation_Project/
|-- config/
|   `-- config.py              # URL, credentials, timeouts, product data, expected messages
|-- pages/                     # Page Object Model
|   |-- base_page.py           # shared waits, click/type helpers, header, menu, logout
|   |-- login_page.py
|   |-- inventory_page.py      # products list, sorting, add/remove, product details
|   |-- cart_page.py
|   |-- checkout_page.py       # Checkout: Your Information
|   `-- overview_page.py       # Checkout: Overview + Checkout: Complete
|-- tests/                     # 55 test cases (test_*.py)
|-- reports/                   # generated HTML reports
|-- screenshots/               # automatic failure screenshots
|-- utilities/
|   `-- helpers.py             # price parsing, money rounding, unique file names
|-- conftest.py                # fixtures, browser options, screenshot-on-failure hook
|-- pytest.ini                 # pytest settings and markers
|-- requirements.txt
`-- README.md
```

## 6. Configuration (environment variables, optional)

| Variable | Default | Meaning |
|---|---|---|
| `BASE_URL` | `https://www.saucedemo.com/` | Site under test |
| `BROWSER` | `chrome` | Default browser |
| `HEADLESS` | `false` | `true` = no window |
| `CHROMEDRIVER_PATH` | (empty) | Use a specific chromedriver instead of Selenium Manager |
| `CHROME_BINARY` | (empty) | Use a specific Chrome executable |

## 7. Troubleshooting

| Problem | Fix |
|---|---|
| `SessionNotCreatedException-only supports Chrome version X` | An old `chromedriver` on your PATH is overriding Selenium Manager. Delete it, or update Chrome. |
| `ModuleNotFoundError: config` | Run `pytest` from inside `SauceDemo_Automation_Project/`. |
| Chrome shows "Change your password" | The framework already disables this popup. If it still appears, run with `--headless`. |
| Tests time out | Check your internet connection. Then use `--reruns 1`. |
