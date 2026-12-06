# PARAN_BSIT-3B_STQA_FINAL_PROJECT

**Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application**

IT-TESTQUA31 - Testing & Quality Assurance - Final Project - Student: PARAN (BSIT-3B) - Instructor: Mr. Joie Velasco
GitHub: [paste repository link]

| Folder | Contents |
|---|---|
| source/ | `SauceDemo_Automation_Project`: the POM framework with 55 automated tests (see its README) |
| docs/ | 01 Title & Description - 02 SRS - 03 Test Plan - 04 Test Scenarios - 06 Test Scripts - 07 Execution Report - 09 Summary Report - 10 User Manual - 11 Technical Documentation (.docx + .md) |
| test-cases/ | 55 documented test cases (05): Excel workbook + Word document |
| test-reports/ | pytest-html execution report (generate with the command below) |
| screenshots/ | Evidence of key pages and bugs; failure screenshots are generated automatically |
| bug-reports/ | 8 defect reports (08) in the instructor's template |
| presentation/ | Slides (.pptx, 12) and a live-demo / defense script |

## Quick start
```
cd source/SauceDemo_Automation_Project
pip install -r requirements.txt
pytest --html=reports/test_report.html --self-contained-html
```
