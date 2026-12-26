# CareFlow QA: Test Automation for a Healthcare Scheduling App

[![QA Automation](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg?branch=main)](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml)

A QA portfolio project by Jubair Bokht. It contains a small appointment scheduling app and the automated tests that check it, through both the API and the browser. All patients are fictional.

- **About 50 automated tests**, written in Python with Pytest and Playwright
- **98% of the app's code covered** by the API tests, and the build fails below 95%
- **Every code push and pull request** is linted and tested in GitHub Actions
- **Every requirement is matched to its tests** in a [traceability matrix](docs/TRACEABILITY.md)

![The CareFlow page refusing a second booking for the same patient, date and department](docs/images/double-booking-rejected.png)

*The app refusing a double booking. Before the fix below, it saved both appointments.*

## Bugs found and fixed

| Bug | Why it matters | Fix |
|---|---|---|
| The same appointment could be booked twice | Duplicate visits on the schedule | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Appointments could be booked in the past, or on dates that don't exist, such as February 30 | Visits that can never happen | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| An impossible birth date crashed the request with a server error | The user gets no explanation | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Rejected fields showed `[object Object]` instead of a message | The user can't tell what to correct | [PR #6](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/6), [PR #7](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/7) |
| Browser tests failed even when the app worked | A test suite that fails for the wrong reason can't be trusted | [PR #3](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/3) |

PR #2 has a full bug report for each booking bug: severity, steps to reproduce, expected and actual results, and cause. Each app bug now has a regression test.

## What is tested

| Layer | Tools | Examples |
|---|---|---|
| API | Pytest, FastAPI TestClient | Validation, missing records, booking rules, SQL injection-like input, saved data |
| Browser | Playwright, Chromium | Registering, scheduling, cancelling, error messages |
| Code quality | Ruff, coverage.py | Likely mistakes, import order, minimum coverage |

- **Independent API tests.** Each one starts with its own empty database, so tests can't affect each other.
- **Evidence for failures.** A failing browser test saves a screenshot and a step-by-step Playwright trace, which CI uploads.
- **Dates that don't expire.** Booking tests count from today instead of relying on fixed future dates.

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
