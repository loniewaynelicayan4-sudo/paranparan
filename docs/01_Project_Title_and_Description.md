# Project Title and Description

## Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application

| | |
|---|---|
| Course | IT-TESTQUA31 – Testing & Quality Assurance |
| Student | PARAN |
| Year & Section | BSIT-3B |
| Instructor | Mr. Joie Velasco |
| Date | [Submission date] |


## 1. Project Overview
This project builds and runs an automated testing framework for **SauceDemo (Swag Labs)**, https://www.saucedemo.com/. SauceDemo is a demo online shop. A user can log in, browse products, add items to a cart, manage the cart, check out, and log out.

The framework uses **Python 3**, **Pytest** and **Selenium WebDriver**. It follows the **Page Object Model (POM)** design pattern and contains **55 automated test cases** across all six required modules plus the special test accounts. It also includes positive, negative, boundary, UI, data-validation, navigation, security (access-control) and regression tests.

## 2. Objectives
1. Apply software testing principles and methods to a real web application.
2. Develop automated test scripts using Python, Selenium WebDriver and Pytest.
3. Implement the Page Object Model so locators and actions are reusable and separate from test logic.
4. Perform positive, negative, boundary, functional, UI and regression testing.
5. Use reliable locators (ID, NAME, CSS selector, XPath, CLASS_NAME) and **explicit waits** (WebDriverWait). Do not use `time.sleep()`.
6. Organize tests with Pytest fixtures, parametrization, markers and assertions.
7. Generate HTML test reports and capture screenshots automatically when a test fails.
8. Identify, document and analyze defects and anomalies, and keep application defects separate from automation-script failures.
9. Produce professional testing documentation (SRS, Test Plan, Test Cases, reports, manuals).

## 3. Scope Summary
| Module | Automated test cases |
|---|---|
| Login & Authentication | 10 |
| Special Accounts | 4 |
| Product Inventory | 13 |
| Shopping Cart | 8 |
| Checkout Information | 8 |
| Checkout Overview | 7 |
| Order Completion & Logout | 5 |
| **Total** | **55** |

## 4. Technologies
Python 3.x - Selenium WebDriver 4 - Pytest - pytest-html - pytest-xdist - pytest-rerunfailures - WebDriverWait - Google Chrome (plus Firefox and Edge for cross-browser runs) - VS Code - Git and GitHub.

## 5. Expected Outcome
A working, documented and repeatable automation suite. It can be run with a single command (`pytest`) and produces an HTML report, with failure screenshots, as evidence of execution.
