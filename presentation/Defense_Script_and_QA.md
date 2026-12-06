# Presentation and Defense Script (live demo checklist)

Follow the 10 items required in Section XIV, in order.

| # | Required item | What to say / do | Command |
|---|---|---|---|
| 1 | Purpose and objectives | Slides 1–2 | – |
| 2 | SauceDemo and its functionality | Show the site live: log in, add an item, check out | browser |
| 3 | Framework architecture | Slide 4; show the folder tree in VS Code | – |
| 4 | POM implementation | Open `pages/base_page.py`, then `pages/inventory_page.py`; explain locators vs. tests | – |
| 5 | Execute tests with Pytest | Run the smoke suite | `pytest -m smoke` |
| 6 | Positive and negative login | Run the login module; point at the parametrized IDs | `pytest tests/test_login.py -v` |
| 7 | Product, cart and checkout automation | | `pytest tests/test_inventory.py tests/test_cart.py tests/test_checkout.py` |
| 8 | Generate and open the HTML report | | `pytest --html=reports/test_report.html --self-contained-html` |
| 9 | Explain failed tests and defects | Bug report slides; show the BUG-004 screenshot; explain "defect vs. script failure" | – |
| 10 | Recommendations | Last slide | – |

## Likely defense questions (prepare the answers)
1. **Why explicit waits instead of `time.sleep`?** `sleep` always waits the full time and can still be too short. WebDriverWait polls until the condition is true, so it is faster and more reliable.
2. **Why is the implicit wait 0?** Mixing implicit and explicit waits gives unpredictable total timeouts.
3. **What does `yield` do in the driver fixture?** The code before it is setup (start the browser). The code after it is teardown (`quit`), and it runs even if the test fails.
4. **How do you get unique screenshot names in parallel runs?** Test node id + xdist worker id (`PYTEST_XDIST_WORKER`) + microsecond timestamp.
5. **How do you tell an app defect from a script failure?** Re-run the test, reproduce it manually, check the screenshot and the error type. A wrong locator or a timeout on a working page is a script issue.
6. **Why does problem_user pass the login test but has bugs?** The test asserts only the documented behaviour (it can log in). Its quirks are recorded as observations, as the guideline requires.
7. **How is tax verified?** round_half_up(item_total × 0.08). Example: 39.98 × 0.08 = 3.1984, so $3.20; total $43.18.
8. **What locator strategies do you use?** ID, NAME, CSS, XPath and CLASS_NAME. Point to `login_page.py` and `inventory_page.get_price_of()`.
