# Test Scripts
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


The complete Selenium and Pytest source code is in `source/SauceDemo_Automation_Project/` and on GitHub at [repository link].

| File | Purpose | Tests |
|---|---|---|
| tests/test_login.py | Valid, invalid, empty, locked, case-sensitivity, error close, UI | 10 |
| tests/test_accounts.py | problem / performance_glitch / error / visual user login | 4 |
| tests/test_inventory.py | Page load, count, names, prices, add/remove, 4 sorts, descriptions, details | 13 |
| tests/test_cart.py | Open, items, price/qty, remove, remove all, continue, checkout, refresh | 8 |
| tests/test_checkout.py | Valid info, 4 required-field cases, numeric postal, cancel, boundary input | 8 |
| tests/test_overview.py | Items, item total, tax, total, cancel, finish, payment/shipping info | 7 |
| tests/test_order.py | End-to-end order, success message, Back Home | 3 |
| tests/test_logout.py | Logout, access after logout | 2 |
| **Total** | | **55** |

Supporting code: `pages/` (6 page-object files, 7 classes), `conftest.py` (fixtures and screenshot hook), `config/config.py`, `utilities/helpers.py`, `pytest.ini`.
