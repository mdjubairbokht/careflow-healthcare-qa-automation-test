# CareFlow Healthcare | QA Automation Engineering

<p align="center">
  <strong>Healthcare Scheduling Application & End-to-End Test Automation</strong>
</p>

<p align="center">
  <a href="https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml">
    <img src="https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg" alt="GitHub Actions">
  </a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-0D9488" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-0D9488" alt="FastAPI">
  <img src="https://img.shields.io/badge/Pytest-Testing-0D9488" alt="Pytest">
  <img src="https://img.shields.io/badge/Playwright-E2E-0D9488" alt="Playwright">
  <img src="https://img.shields.io/badge/SQLite-Database-0D9488" alt="SQLite">
  <img src="https://img.shields.io/badge/Docker-Containerization-0D9488" alt="Docker">
</p>

---

## About the Project

**CareFlow** is an independent healthcare scheduling application and QA automation portfolio project.

Built with Python, FastAPI, SQLite, Pytest, and Playwright, it demonstrates how to test application functionality across REST APIs, browser workflows, business rules, and data persistence.

The goal is to demonstrate a practical quality engineering approach:

- Validate application functionality and business rules.
- Test positive, negative, and boundary scenarios.
- Automate real user workflows.
- Execute repeatable regression tests through CI/CD.

> **Important:** This project uses fictional patient data. It is not Epic software, a production EHR, or a HIPAA-compliant medical system.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Database | SQLite |
| API Automation | Pytest |
| Browser Automation | Playwright |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| API Documentation | Swagger / OpenAPI |
| Version Control | Git and GitHub |

## Application Features

### Patient Management
- Register fictional patients through the browser.
- Search and retrieve patient records through API endpoints.
- Retrieve patient history through the API.

### Appointment Management
- Schedule patient appointments.
- Reschedule appointments through the API.
- Cancel appointments.
- Validate scheduling rules and appointment lifecycle behavior.

### Application Interface
- Browser-based scheduling interface.
- Patient and appointment counts.
- User-facing validation messages.
- Automatically generated API documentation.

---

## System Architecture

The architecture below illustrates how the application, database, automation framework, and CI pipeline interact.

```mermaid
flowchart TB
    USER["User"]
    UI["CareFlow Web Interface"]
    API["FastAPI Application"]
    DB[("SQLite Database")]

    USER --> UI
    UI --> API
    API --> DB

    subgraph AUTOMATION["QA Automation Framework"]
        PYTEST["API Testing<br/>Pytest"]
        PLAYWRIGHT["Browser Testing<br/>Playwright"]
        VALIDATION["Business Rule Validation"]
    end

    PYTEST --> API
    PLAYWRIGHT --> UI
    VALIDATION --> API

    subgraph CI["Continuous Integration"]
        ACTIONS["GitHub Actions"]
        RESULTS["Test Execution Results"]
    end

    ACTIONS --> AUTOMATION
    AUTOMATION --> RESULTS
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Web Interface | Provides patient and appointment workflows |
| FastAPI | Handles application logic and REST API requests |
| SQLite | Stores application data |
| Pytest | Executes API regression tests |
| Playwright | Automates browser-based workflows |
| GitHub Actions | Runs configured automated checks |

---

## QA Automation Coverage

The test framework focuses on functional validation, negative testing, and application business rules.

| Testing Area | Validation |
|---|---|
| Patient API | Registration, retrieval, and search |
| Appointment API | Scheduling, rescheduling, and cancellation |
| Input Validation | Missing, malformed, and invalid values |
| Business Rules | Past dates and conflicting appointments |
| Negative Testing | Missing resources and invalid requests |
| Security-Oriented Testing | SQL-injection-style input handling |
| Browser E2E | Patient registration and appointment workflows |
| Persistence | Application data behavior after interactions and reloads |

### Example Test Scenarios

| Test ID | Scenario | Expected Result |
|---|---|---|
| CF-API-001 | Register a valid patient | Registration succeeds |
| CF-API-002 | Submit missing required fields | Request is rejected |
| CF-API-003 | Retrieve an unknown patient | Appropriate not-found response |
| CF-API-004 | Schedule a valid appointment | Appointment is created |
| CF-API-005 | Schedule an appointment in the past | Request is rejected |
| CF-API-006 | Attempt a conflicting booking | Conflict is rejected |
| CF-API-007 | Cancel an appointment | Appointment is cancelled |
| CF-UI-001 | Register patient through browser | Success feedback appears |
| CF-UI-002 | Schedule appointment through browser | Workflow completes successfully |

These are examples. The [traceability matrix](docs/TRACEABILITY.md) matches every requirement to its automated tests.

---

## Repository Structure

```text
careflow-healthcare-qa-automation-test/
│
├── .github/
│   └── workflows/
│       └── qa-tests.yml
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── api/
│   │   ├── test_patients.py
│   │   ├── test_appointments.py
│   │   ├── test_booking_rules.py
│   │   └── test_workflows_extended.py
│   │
│   ├── ui/
│   │   ├── conftest.py
│   │   ├── helpers.py
│   │   ├── test_cancellation.py
│   │   ├── test_error_messages.py
│   │   ├── test_failure_evidence.py
│   │   └── test_workflows.py
│   │
│   └── conftest.py
│
├── scripts/
│   └── run_ui_tests.py
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DEVELOPMENT.md
│   ├── TEST_PLAN.md
│   ├── TRACEABILITY.md
│   ├── REAL_WORLD_SCENARIOS.md
│   └── DEFECT_TEMPLATE.md
│
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── pytest.ini
├── requirements.in
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test.git

cd careflow-healthcare-qa-automation-test
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

## Run the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

Open the following URLs:

| Resource | Address |
|---|---|
| Web Application | http://127.0.0.1:8000 |
| Swagger / OpenAPI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

---

## Run Automated Tests

### API Regression Tests

```bash
python -m pytest tests/api -v
```

### Browser End-to-End Tests

Install Chromium:

```bash
python -m playwright install chromium
```

Run the UI test runner:

```bash
python scripts/run_ui_tests.py
```

### Code Quality and Coverage

```bash
ruff check .

python -m pytest tests/api --cov
```

The build fails if API tests cover less than 95% of the application code.

---

## CI/CD Pipeline

The project includes a GitHub Actions workflow:

`.github/workflows/qa-tests.yml`

It runs linting, API tests and browser tests on every push and pull request. When a browser test fails, it saves a screenshot and a Playwright trace.

**View workflow execution:**

[CareFlow GitHub Actions](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions)

---

## Docker

Build and start the application:

```bash
docker compose up --build
```

Access the application:

[http://localhost:8000](http://localhost:8000)

Stop the containers:

```bash
docker compose down
```

The Docker Compose configuration uses a named volume for demo database persistence.

---

## QA Documentation

The `docs/` directory contains supporting quality engineering documentation.

| Document                  | Purpose                                 |
| ------------------------- | --------------------------------------- |
| `TEST_PLAN.md`            | Testing scope, objectives, and approach |
| `TRACEABILITY.md`         | Requirement-to-test mapping             |
| `REAL_WORLD_SCENARIOS.md` | Healthcare scheduling scenarios         |
| `DEFECT_TEMPLATE.md`      | Structured defect reporting             |
| `ARCHITECTURE.md`         | Application architecture documentation  |
| `DEVELOPMENT.md`          | Failure traces and dependency updates   |

---

## Engineering Roadmap

Planned improvements to make the framework more maintainable and comprehensive:

- [ ] Implement a reusable API automation client.
- [ ] Introduce Playwright Page Object Model.
- [ ] Expand boundary-value and negative testing.
- [ ] Add database integrity and transaction validation.
- [ ] Expand browser coverage.
- [ ] Introduce accessibility testing.
- [ ] Improve CI reporting and diagnostics.

---

## Limitations and Responsible Use

CareFlow is a demonstration application designed for learning and portfolio purposes.

It does not implement all security and privacy controls required for a production healthcare system, including:

- Production authentication and authorization.
- Role-based access control.
- Comprehensive data encryption.
- Audit logging.
- HIPAA compliance.
- Real FHIR integrations.
- Production EHR interoperability.

Only fictional, synthetic data should be used.

A production healthcare system requires professional security, privacy, compliance, and clinical workflow validation.

---

## About This Project

CareFlow Healthcare QA Automation is an independent portfolio project demonstrating practical software quality engineering.

It highlights my approach to:

- REST API test automation.
- Browser-based end-to-end testing.
- Functional and negative testing.
- Business rule validation.
- Test planning and traceability.
- CI/CD automation.

**Developer:** Jubair Bokht

**GitHub:** [github.com/mdjubairbokht](https://github.com/mdjubairbokht)

**Repository:** [CareFlow Healthcare QA Automation](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test)

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
