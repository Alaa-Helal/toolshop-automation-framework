# Toolshop Web Test Automation Framework

Full Web Test Automation Framework for [Practice Software Testing – Toolshop](https://practicesoftwaretesting.com) built with **Selenium, Python, and pytest**.

## Project Structure

```text
toolshop_automation_framework/
├── .github/workflows/ci.yml   # GitHub Actions CI (chrome & firefox, smoke)
├── config/config.py           # Centralized config & environment variables
├── core/
│   ├── driver_factory.py      # Chrome / Firefox WebDriver factory (--headless)
│   └── logger.py              # Console + per-worker file logger
├── data/
│   ├── test_data.json         # Valid credentials, sort options, billing address
│   └── invalid_logins.csv     # Invalid login cases for parametrize
├── pages/
│   ├── base_page.py           # Explicit waits, stale-element retry, action logging
│   ├── home_page.py           # Product list, sort, search, nav
│   ├── login_page.py          # Authentication page
│   ├── product_page.py        # Product details & add to cart
│   └── cart_page.py           # Cart, quantity, checkout & confirmation
├── tests/
│   ├── conftest.py            # Fixtures, CLI options, failure screenshot hook
│   ├── test_login.py          # Valid + 3 invalid login tests (parametrized)
│   ├── test_catalog.py        # List, sort, search (parametrized), product details
│   ├── test_cart.py           # Add to cart, total, quantity, remove
│   └── test_purchase_e2e.py   # Full E2E purchase flow
├── pytest.ini                 # Markers & report configuration
├── requirements.txt           # Python dependencies
└── README.md
```

## Setup

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

## How to Run Each Suite

```bash
# Smoke suite (Chrome, headless, parallel)
pytest -m smoke --browser chrome --headless -n 2

# Smoke suite (Firefox)
pytest -m smoke --browser firefox --headless -n 2

# Full regression suite
pytest -m regression --browser chrome --headless -n 2

# Entire test suite with rerun on flaky failure
pytest --browser chrome --headless -n 2 --reruns 1

# Run by priority
pytest -m p1
```

## Flaky Test Problem & Fix

On the Toolshop product listing and cart pages, Angular re-renders DOM nodes asynchronously right after sorting or searching.
This occasionally caused `StaleElementReferenceException` when calling `.text` or `.click()` on previously located elements.
I removed all implicit waits and never used `time.sleep()`, switching strictly to `WebDriverWait` explicit waits.
In `BasePage`, I implemented a `_retry_on_stale` helper that retries actions up to 3 times when a stale element occurs.
This stabilized parallel (`-n 2`) runs across both Chrome and Firefox without slowing down the suite.

## Reports & CI Screenshots

- Add screenshot of passing HTML report here (`reports/report.html`)
- Add screenshot of green GitHub Actions workflow run here

## How I Used AI

1. **Prompt 1:** *"Generate a BasePage with explicit waits and a stale element retry helper in Selenium Python."*
   - **What was wrong/missing:** The initial snippet mixed `implicitly_wait(10)` with `WebDriverWait`, which can cause unpredictable timeouts.
   - **How I fixed it:** Set `driver.implicitly_wait(0)` in `driver_factory.py` and used explicit waits exclusively inside `BasePage`.

2. **Prompt 2:** *"Create a GitHub Actions workflow to run pytest smoke tests on Chrome and Firefox in parallel."*
   - **What was wrong/missing:** The artifact upload step did not include `if: always()`, so failed runs did not upload screenshots or logs.
   - **How I fixed it:** Added `if: always()` to the `actions/upload-artifact@v4` step and separated artifact names by browser matrix.

3. **Prompt 3:** *"Write a pytest logger that works safely with pytest-xdist -n 2."*
   - **What was wrong/missing:** All workers wrote to the same log file, causing interleaved and corrupted lines.
   - **How I fixed it:** Read `PYTEST_XDIST_WORKER` from environment variables so each parallel worker writes to its own `logs/test_<worker>.log`.
