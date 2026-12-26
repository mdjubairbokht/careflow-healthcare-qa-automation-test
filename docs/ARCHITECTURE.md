# System and Automation Architecture

The repository contains a small local application under test (AUT) plus independent automated tests.

- **Presentation:** Plain HTML, accessible form labels, vanilla JavaScript using `fetch`.
- **Service:** FastAPI routes under `/api`.
- **Persistence:** SQLite, parameterized SQL queries.
- **API automation:** pytest + FastAPI TestClient, separate SQLite database per test.
- **UI automation:** Playwright + Chromium, isolated web server and temporary SQLite database.
- **Code checks:** Ruff linting, configured in `pyproject.toml`.
- **Coverage:** The API tests must cover at least 95% of `app/`, counting lines and branches. Browser tests are not included in this figure.
- **Dependencies:** `requirements.in` lists the direct dependencies; `requirements.txt` is generated from it and pins every exact version.
- **CI:** Separate lint, API and browser jobs. The API and browser jobs each upload their results as a JUnit XML file. When a browser test fails, its job also uploads a screenshot and a Playwright trace (a step-by-step recording). The coverage summary appears in the API job log.

The application is intentionally not an EHR. It models only a narrow scheduling workflow to allow reproducible QA demonstrations.

## Known gaps
- No authentication or access control.
- No real clinical data or Epic integration.
- Date format validation does not reject all impossible calendar dates.
- When the API rejects a field's format or length, the page shows `[object Object]` instead of a readable message. `test_too_short_department_shows_readable_error` records this as a known bug.
- No concurrency or load tests.
- SQLite is suitable for a local demonstration, not representative of large hospital deployments.
