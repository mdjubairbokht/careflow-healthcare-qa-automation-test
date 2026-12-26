# CareFlow QA | Healthcare Scheduling Test Automation


[![QA Automation](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg)](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml)

CareFlow is a large healthcare scheduling app with a complete automated test suite around it. It shows how I approach QA: test the rules, test what the user sees, and run every check on each change.

**Built with:** Python, FastAPI, SQLite, Pytest, Playwright, Docker and GitHub Actions

*All patient data is made up. This is a portfolio project, not a medical system.*

![The CareFlow page refusing a second booking for the same patient, date and department](docs/images/double-booking-rejected.png)

*The app refusing a double booking. Before the fix below, it saved both appointments.*

## What the app does

- **Patients:** register patients in the browser, and search them or view their history through the API.
- **Appointments:** book and cancel in the browser, and reschedule through the API.
- **Booking rules:** past dates, impossible dates and double bookings are refused with a clear message.
- **Live counts:** patient and appointment totals update on the page.
- **API docs:** interactive documentation is generated automatically.

## What the tests cover

- **Bad input:** missing, too short, too long or badly formatted values.
- **Business rules:** double bookings, past dates and appointments that were already cancelled.
- **Security basics:** input written to look like SQL injection.
- **Real user journeys:** registering, booking and cancelling in a real browser.
- **Saved data:** changes are still there after a page reload.

## Bugs found and fixed

| Bug | Why it matters | Fix |
|---|---|---|
| The same appointment could be booked twice | Duplicate visits on the schedule | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Appointments could be booked in the past, or on dates that don't exist, such as February 30 | Visits that can never happen | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| An impossible birth date crashed the request with a server error | The user gets no explanation | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Rejected fields showed `[object Object]` instead of a message | The user can't tell what to correct | [PR #6](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/6), [PR #7](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/7) |
| Browser tests failed even when the app worked | A test suite that fails for the wrong reason can't be trusted | [PR #3](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/3) |

PR #2 has a full bug report for each booking bug: severity, steps to reproduce, expected and actual results, and cause. Each app bug now has a regression test.

## Where to look first

1. [Booking rule tests](tests/api/test_booking_rules.py): regression tests grouped by the bug they cover
2. [Browser error message tests](tests/ui/test_error_messages.py): what a user sees when something goes wrong
3. [Test plan](docs/TEST_PLAN.md): scope, risks, and entry and exit criteria
4. [CI runs](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions): results for every change

## Run it yourself

You need Python 3.11 or newer.

```bash
git clone https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test.git
cd careflow-healthcare-qa-automation-test
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Run the tests**

```bash
python -m pytest tests/api --cov          # API tests and coverage
python -m playwright install chromium     # needed once, before the browser tests
python scripts/run_ui_tests.py            # browser tests; starts its own server
```

**Open the app**

```bash
uvicorn app.main:app --reload
```

The app is at http://127.0.0.1:8000 and its API documentation is at http://127.0.0.1:8000/docs. To use Docker instead, run `docker compose up --build` and open http://localhost:8000.

## Project layout

```text
app/                  The scheduling app (FastAPI, SQLite, plain HTML and JavaScript)
tests/api/            API tests
tests/ui/             Browser tests
scripts/              Browser test runner
docs/                 Test plan, traceability, architecture, defect template
.github/workflows/    CI: linting, API tests, browser tests
```

See the [development guide](docs/DEVELOPMENT.md) for linting, failure traces and dependency updates, and the [architecture notes](docs/ARCHITECTURE.md) for design and known gaps.

## How it was built

I used Claude, an AI coding assistant, on this project. It wrote the code in pull requests #1 to #5 and helped write this README.

For #6 and #7, Claude suggested the code and test changes step by step. I applied them in VS Code, ran the tests before and after each change, fixed a lint error, and opened and merged both pull requests.

## Limits

This is a demonstration, not a medical records system. It has no login, access control, encryption or audit log, so never enter real patient information. It is not connected to Epic or any hospital system. Load and security testing are out of scope.

## License

[MIT](LICENSE)
