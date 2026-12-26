# CareFlow QA | Healthcare Scheduling Test Automation


[![QA Automation](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg)](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml)

CareFlow is a focused healthcare scheduling app with a complete automated test suite around it. It shows how I approach QA: test the rules, test what the user sees, and run every check on each change.

**Built with:** VS Code, Python, FastAPI, SQL, SQLite, Pytest, Playwright, Docker, CI/CD and GitHub Actions

*All patient data is made up. This is a portfolio project, not a medical system.*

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

![The CareFlow page refusing a second booking for the same patient, date and department](docs/images/double-booking-rejected.png)

*The app refusing a double booking. Before the fix, it saved both appointments.*

| Bug | Why it matters | Fix |
|---|---|---|
| The same appointment could be booked twice | Duplicate visits on the schedule | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Appointments could be booked in the past, or on dates that don't exist, such as February 30 | Visits that can never happen | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| An impossible birth date crashed the request with a server error | The user gets no explanation | [PR #2](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/2) |
| Rejected fields showed `[object Object]` instead of a message | The user can't tell what to correct | [PR #6](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/6), [PR #7](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/7) |
| Browser tests failed even when the app worked | A test suite that fails for the wrong reason can't be trusted | [PR #3](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/pull/3) |

PR #2 has a full bug report for each booking bug: severity, steps to reproduce, expected and actual results, and cause. Each app bug now has a regression test.

## Quick start

You need [Python 3.11 or newer](https://www.python.org/downloads/) and Git.

**Windows (PowerShell)**

```powershell
git clone https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test.git
cd careflow-healthcare-qa-automation-test
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app.main:app --reload
```

**macOS or Linux**

```bash
git clone https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test.git
cd careflow-healthcare-qa-automation-test
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m uvicorn app.main:app --reload
```

Then open:

- **The app:** http://127.0.0.1:8000
- **The API docs:** http://127.0.0.1:8000/docs

Press `Ctrl+C` in the terminal to stop the app.

To use Docker instead, run `docker compose up --build` and open http://localhost:8000.

## Run the tests

Do the Quick start first. On Windows, type `.venv\Scripts\python` in place of `.venv/bin/python`.

```bash
.venv/bin/python -m pytest tests/api                # API tests
.venv/bin/python -m playwright install chromium     # needed once, before the browser tests
.venv/bin/python scripts/run_ui_tests.py            # browser tests
```

The [development guide](docs/DEVELOPMENT.md) covers code checks, coverage and dependency updates. The [test plan](docs/TEST_PLAN.md) covers scope and risks.

## Project structure

```text
careflow-healthcare-qa-automation-test/
├── app/
│   └── main.py              The web app: pages, API and booking rules
├── tests/
│   ├── api/                 Tests for the API and booking rules
│   └── ui/                  Tests that use the app in a real browser
├── scripts/
│   └── run_ui_tests.py      Starts the app and runs the browser tests
├── docs/                    Test plan, defects, scenarios and architecture
├── .github/workflows/       Runs every check automatically on GitHub
├── pyproject.toml           Code check and coverage settings
├── requirements.txt         Exact package versions to install
├── requirements.in          Package list that requirements.txt is built from
├── Dockerfile               Builds the app as a container
└── docker-compose.yml       Starts the container with one command
```

## Engineering practices

- **SQL test data:** every API test runs on its own SQLite database, so tests never share data or affect each other.
- **CI with GitHub Actions:** linting, API tests and browser tests run on every push and pull request.
- **Accessible, clear forms:** every field has a label that screen readers can use, and errors explain what to fix.
- **95% coverage minimum:** the build fails if API test coverage drops below it.

## Scope and limitations

CareFlow is a self-contained scheduling application built for demonstration. It uses made-up patient records only, so anyone can run and test it safely.

**What a production version would add:** user logins and roles, encryption, audit logs, connections to other health systems through FHIR, and a security review to meet HIPAA requirements.

## License

[MIT](LICENSE)

Built with help from Claude, an AI coding assistant.
