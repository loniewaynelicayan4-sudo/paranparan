# User Manual – Installing and Running the Framework
| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Prerequisites
1. **Python 3.9+**: download it from python.org. On Windows, tick **"Add Python to PATH"** during setup. Check with `python --version`.
2. **Google Chrome**: the latest version.
3. **Git** (optional, to clone the repository), and **VS Code** (recommended).
4. An internet connection.

## 2. Getting the Project
Either clone it, `git clone [your GitHub link]`, or unzip `PARAN_BSIT-3B_STQA_FINAL_PROJECT.zip`. Then open `source/SauceDemo_Automation_Project` in VS Code.

## 3. Installation (one time)
Open a terminal in VS Code (**Terminal > New Terminal**), then run:
```
python -m venv venv
venv\Scripts\activate          (Windows)
source venv/bin/activate        (macOS/Linux)
pip install -r requirements.txt
```
ChromeDriver does **not** need to be downloaded. Selenium Manager fetches it automatically on the first run.

## 4. Running Tests
| What | Command |
|---|---|
| All tests | `pytest` |
| One file | `pytest tests/test_cart.py` |
| One test | `pytest tests/test_login.py::test_tc_login_001_valid_credentials` |
| Only smoke tests | `pytest -m smoke` |
| Only negative tests | `pytest -m negative` |
| HTML report | `pytest --html=reports/test_report.html --self-contained-html` |
| Terminal summary | `pytest -v -ra` |
| Hidden browser | `pytest --headless` |
| Firefox / Edge | `pytest --browser firefox` |
| Parallel | `pytest -n 4` |
| Retry once on network errors | `pytest --reruns 1` |

## 5. Reading the Results
* **Terminal:** each test shows PASSED, FAILED or SKIPPED, followed by a summary line such as `55 passed in 110s`.
* **HTML report:** open `reports/test_report.html` in Chrome. Use the filters (Passed/Failed), expand a test to see its log, and failed tests show the embedded screenshot.
* **Screenshots:** `screenshots/` holds a PNG for each failed test.

## 6. Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| `'pytest' is not recognized` | venv not active | Activate the venv, or use `python -m pytest` |
| `ModuleNotFoundError: config` | Wrong folder | `cd` into SauceDemo_Automation_Project |
| `SessionNotCreatedException` | Old chromedriver on PATH | Delete it and update Chrome |
| Many TimeoutException errors | Slow or no internet | Check the network; then `--reruns 1` |
| "Change your password" popup | Chrome leak detection | Already disabled; otherwise use `--headless` |
