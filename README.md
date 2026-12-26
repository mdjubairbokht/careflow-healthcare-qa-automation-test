# CareFlow QA | Healthcare Scheduling Test Automation


[![QA Automation](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg)](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml)

CareFlow is a large healthcare scheduling app with a complete automated test suite around it. It shows how I approach QA: test the rules, test what the user sees, and run every check on each change.

**Built with:** VC Code, Python, FastAPI, SQL, SQLite, Pytest, Playwright, Docker CI/CD and GitHub Actions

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

## Quick start
 
Requires **Python 3.11+**.
 
```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000** for the working web app and **http://127.0.0.1:8000/docs** for Swagger/OpenAPI documentation.

## Run API regression tests

```bash
python -m pytest tests/api -v
```

Each test runs against a separate temporary SQLite database. No external API credentials or live patient records are required.

## Run code checks and coverage

```bash
ruff check .
python -m pytest tests/api --cov
```

The first command checks the code for common mistakes; `ruff check --fix .` repairs the simple ones. The second fails if the API tests cover less than 95% of the application code. CI runs both.

## Change a dependency

Exact versions are pinned in `requirements.txt`, which is generated. Edit `requirements.in`, then regenerate it with [uv](https://docs.astral.sh/uv/):

```bash
uv pip compile requirements.in --universal --python-version 3.11 -o requirements.txt
```

Add `--upgrade` to move every package to its newest allowed version.

## Run browser end-to-end tests

```bash
python -m playwright install chromium
python scripts/run_ui_tests.py
```

The UI test runner launches a local test server and records JUnit results. Chromium must be installed first.

## Docker deployment

```bash
docker compose up --build
```

Open http://localhost:8000. Named volume `careflow-data` persists the demo database.

## Project structure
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
- Automated positive/negative API cases and state transitions
- Parameterized HTTP input and schema contracts
- Browser automation covering real UI-to-API workflows
- **CI with GitHub Actions:** linting, API tests and browser tests run on every push and pull request.
- **Accessible, clear forms:** every field has a label that screen readers can use, and errors explain what to fix.
- **95% coverage minimum:** the build fails if API test coverage drops below it.

## Scope and limitations

CareFlow is a self-contained scheduling application built for demonstration. It uses made-up patient records only, so anyone can run and test it safely.

**What a production version would add:** user logins and roles, encryption, audit logs, connections to other health systems through FHIR, and a security review to meet HIPAA requirements.

## Evidence for reviewers

1. Run the API suite and capture its pass/fail summary.
2. Run browser tests and capture the live UI and execution report.
3. Check the GitHub **Actions** tab for CI results.
4. See [`docs/REAL_WORLD_SCENARIOS.md`](docs/REAL_WORLD_SCENARIOS.md) and [`docs/TRACEABILITY.md`](docs/TRACEABILITY.md).

## Publishing to GitHub

Create a new public repository, upload all files **including `.github`**, and change the account and repository name in the badge above to match your own copy. Pin the repository on your profile once the CI workflow passes.

## License
MIT. This project is for learning and portfolio demonstration.
