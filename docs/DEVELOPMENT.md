# Development Guide

Set up the project first by following "Quick start" in the [README](../README.md).

The commands below assume the virtual environment is active. On macOS or Linux, run `source .venv/bin/activate`. In Windows PowerShell, run `.venv\Scripts\Activate.ps1`.

## Check the code

```bash
ruff check .
```

This looks for common mistakes. `ruff check --fix .` repairs the simple ones. CI runs the same check.

## Check coverage

```bash
python -m pytest tests/api --cov
```

This fails if the API tests cover less than 95% of the application code. It also lists the lines that no API test reaches.

## Investigate a failed browser test

A failing browser test saves `screenshot.png` and `trace.zip` in `test-results/<test name>/`. For a CI run, download `ui-test-results` from the run's page and unzip it. Then open the trace:

```bash
python -m playwright show-trace "test-results/<test name>/trace.zip"
```

## Change a dependency

Exact versions are pinned in `requirements.txt`, which is generated. Edit `requirements.in`, then regenerate it with [uv](https://docs.astral.sh/uv/):

```bash
uv pip compile requirements.in --universal --python-version 3.11 -o requirements.txt
```

Add `--upgrade` to move every package to its newest allowed version.

## Use Docker

```bash
docker compose up --build
```

Open http://localhost:8000. The `careflow-data` volume keeps the demo database between runs.

## Reset the demo data

The app saves to `demo.db` in the project folder. Stop the app and delete that file to start again. With Docker, the data is in the `careflow-data` volume, which `docker compose down --volumes` deletes.

## Project structure

```text
app/main.py                The scheduling app: FastAPI routes and the web page
tests/api/                 API tests
tests/ui/                  Browser tests (Playwright)
scripts/run_ui_tests.py    Starts a test server and runs the browser tests
requirements.in            Direct dependencies and accepted version ranges
requirements.txt           Exact pinned versions (generated)
pyproject.toml             Lint and coverage settings
pytest.ini                 Pytest settings
.github/workflows/         CI: linting, API tests and browser tests
docs/                      Test plan, traceability, architecture, defect template, scenarios
Dockerfile                 Container build
docker-compose.yml         Local container setup
```
