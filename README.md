# CareFlow Healthcare | QA Automation Engineering

\<p align="center">   \<strong>Healthcare Scheduling Application & End-to-End Test Automation\</strong> \</p>

\<p align="center">   \<a href="[https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml)">     \<img src="[https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions/workflows/qa-tests.yml/badge.svg)" alt="QA Automation CI">   \</a>   \<img src="[https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" alt="FastAPI">   \<img src="[https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest)" alt="Pytest">   \<img src="[https://img.shields.io/badge/Playwright-Browser%20Automation-2EAD33?logo=playwright](https://img.shields.io/badge/Playwright-Browser%20Automation-2EAD33?logo=playwright)" alt="Playwright">   \<img src="[https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)" alt="SQLite">   \<img src="[https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)" alt="Docker">   \<img src="[https://img.shields.io/badge/License-MIT-green.svg](https://img.shields.io/badge/License-MIT-green.svg)" alt="MIT License"> \</p>

---

**CareFlow** is an independent healthcare scheduling application and QA automation portfolio project demonstrating practical Software Quality Assurance and Test Automation Engineering.

Built with Python, FastAPI, SQLite, Pytest, and Playwright, the project demonstrates how to validate REST APIs, healthcare scheduling business rules, browser-based workflows, and application data persistence.

My quality engineering approach focuses on three principles:

- **Validate the rules:** Verify business logic, input constraints, and application behavior.
- **Test the experience:** Ensure real user workflows work correctly through the browser.
- **Automate quality:** Execute repeatable regression checks through CI/CD.

> **Responsible use:** This project uses fictional patient data only. It is not Epic software, a production EHR, or a HIPAA-compliant medical system.

---

## 01. Project Overview

CareFlow simulates common healthcare scheduling workflows and provides an environment for testing application functionality from both API and browser perspectives.

### Application Features

| Module                 | Functionality                                                 |
| ---------------------- | ------------------------------------------------------------- |
| Patient Management     | Register fictional patients and retrieve patient information  |
| Patient Search         | Search patient records through API endpoints                  |
| Patient History        | Retrieve patient history through the API                      |
| Appointment Management | Schedule, reschedule, and cancel appointments                 |
| Scheduling Rules       | Validate dates, conflicts, and appointment lifecycle behavior |
| Dashboard              | Display patient and appointment counts                        |
| API Documentation      | Interactive Swagger/OpenAPI documentation                     |

### Technology Stack

| Layer                | Technology             |
| -------------------- | ---------------------- |
| Programming Language | Python                 |
| Backend Framework    | FastAPI                |
| Database             | SQLite                 |
| API Automation       | Pytest                 |
| Browser Automation   | Playwright             |
| Test Execution       | Pytest                 |
| CI/CD                | GitHub Actions         |
| Containerization     | Docker, Docker Compose |
| API Documentation    | Swagger / OpenAPI      |
| Version Control      | Git, GitHub            |

---

## 02. System Architecture

The project separates application functionality from automated quality validation.

```mermaid
flowchart TB
    U["User / Browser"]
    APP["CareFlow Web Application"]
    API["FastAPI Application"]
    DB[("SQLite Database")]

    U --> APP
    APP --> API
    API --> DB

    subgraph QA["QA Automation Framework"]
        API_TEST["API Automation<br/>Pytest"]
        UI_TEST["Browser E2E<br/>Playwright"]
        DATA_TEST["Data & Workflow Validation"]
    end

    API_TEST --> API
    UI_TEST --> APP
    DATA_TEST --> DB

    subgraph CICD["Continuous Integration"]
        GH["GitHub Actions"]
        RESULTS["Test Execution Results"]
    end

    GH --> QA
    QA --> RESULTS
```

### Architecture Components

- **Application Under Test:** FastAPI provides the healthcare scheduling application and REST API.
- **Database Layer:** SQLite stores application data.
- **API Automation:** Pytest validates endpoints, request handling, responses, and business rules.
- **Browser Automation:** Playwright exercises user-facing workflows.
- **CI/CD:** GitHub Actions automates configured quality checks and test execution.

---

## 03. QA Automation Strategy

The testing framework focuses on functional correctness, negative scenarios, and business rule validation.

### API Testing

| Test Category            | Validation                                             |
| ------------------------ | ------------------------------------------------------ |
| Patient Registration     | Required fields, valid requests, and response behavior |
| Patient Retrieval        | Existing and missing patient records                   |
| Patient Search           | Search functionality and input handling                |
| Appointment Scheduling   | Successful appointment creation                        |
| Appointment Rescheduling | Appointment update behavior                            |
| Appointment Cancellation | Cancellation and lifecycle rules                       |
| Negative Testing         | Missing, malformed, and invalid input                  |
| Persistence Testing      | Stored application data behavior                       |

### Browser End-to-End Testing

Playwright automates user-facing application workflows.

Example scenarios:

- Register a fictional patient through the browser.
- Verify patient registration feedback.
- Schedule an appointment.
- Validate appointment confirmation.
- Verify updated application information.
- Check saved data after a page reload.

### Business Rule Testing

The framework includes scenarios designed to validate:

- Appointment dates in the past.
- Invalid or impossible dates.
- Conflicting appointment bookings.
- Invalid appointment state transitions.
- Attempts to interact with missing resources.

### Security-Oriented Testing

SQL-injection-style input is included in test scenarios to evaluate how the application handles potentially malicious input.

These tests demonstrate basic defensive input testing and do not constitute a complete security assessment.

---

## 04. Example Test Scenarios

| ID         | Scenario                             | Expected Behavior                  |
| ---------- | ------------------------------------ | ---------------------------------- |
| CF-API-001 | Register a valid patient             | Patient registration succeeds      |
| CF-API-002 | Submit missing required fields       | Request is rejected                |
| CF-API-003 | Retrieve an unknown patient          | Appropriate not-found response     |
| CF-API-004 | Schedule a valid appointment         | Appointment is created             |
| CF-API-005 | Schedule an appointment in the past  | Request is rejected                |
| CF-API-006 | Attempt a conflicting booking        | Conflict is rejected               |
| CF-API-007 | Cancel an appointment                | Appointment is cancelled           |
| CF-UI-001  | Register patient through browser     | Success feedback is displayed      |
| CF-UI-002  | Schedule appointment through browser | Appointment workflow succeeds      |
| CF-DB-001  | Verify saved application data        | Data remains available as expected |

*These are representative test scenarios; actual implementation and execution status should be verified in the test suite.*

---

## 05. Repository Structure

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
│   │   └── test_workflows_extended.py
│   │
│   ├── ui/
│   │   ├── conftest.py
│   │   └── test_workflows.py
│   │
│   └── conftest.py
│
├── scripts/
│   └── run_ui_tests.py
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── TEST_PLAN.md
│   ├── TRACEABILITY.md
│   ├── REAL_WORLD_SCENARIOS.md
│   └── DEFECT_TEMPLATE.md
│
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 06. Getting Started

### Prerequisites

- Python 3.11 or newer
- Git
- pip

### Step 1: Clone the repository

```bash
git clone https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test.git

cd careflow-healthcare-qa-automation-test
```

### Step 2: Create a virtual environment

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

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

---

## 07. Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Open the following URLs:

| Resource                 | URL                                                        |
| ------------------------ | ---------------------------------------------------------- |
| CareFlow Web Application | [http://127.0.0.1:8000](http://127.0.0.1:8000)             |
| Swagger / OpenAPI        | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)   |
| ReDoc                    | [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) |

---

## 08. Execute Automated Tests

### Run API Regression Tests

```bash
python -m pytest tests/api -v
```

### Run Browser End-to-End Tests

Install the Playwright Chromium browser:

```bash
python -m playwright install chromium
```

Execute the browser test runner:

```bash
python scripts/run_ui_tests.py
```

### Run the Complete Test Suite

```bash
python -m pytest -v
```

### Optional Code Quality and Coverage Checks

If Ruff and pytest-cov are installed and configured:

```bash
ruff check .

python -m pytest tests/api --cov
```

Coverage thresholds should be documented only after they are configured and verified.

---

## 09. Continuous Integration | GitHub Actions

The project includes a GitHub Actions workflow:

`.github/workflows/qa-tests.yml`

The workflow provides an automated environment for configured quality checks and regression testing.

**Review execution history and results:**

[View CareFlow GitHub Actions](https://github.com/mdjubairbokht/careflow-healthcare-qa-automation-test/actions)

The workflow badge at the top of this README links directly to the CI workflow.

---

## 10. Docker Execution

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

## 11. QA Documentation

The `docs/` directory contains supporting quality engineering documentation.

| Document                  | Purpose                                 |
| ------------------------- | --------------------------------------- |
| `TEST_PLAN.md`            | Testing scope, objectives, and approach |
| `TRACEABILITY.md`         | Requirement-to-test mapping             |
| `REAL_WORLD_SCENARIOS.md` | Healthcare scheduling scenarios         |
| `DEFECT_TEMPLATE.md`      | Structured defect reporting             |
| `ARCHITECTURE.md`         | Application architecture documentation  |

---

## 12. Engineering Roadmap

Planned improvements to make the framework more maintainable and comprehensive:

- [ ] Implement a reusable API automation client.
- [ ] Introduce Playwright Page Object Model.
- [ ] Expand boundary-value and negative testing.
- [ ] Add database integrity and transaction validation.
- [ ] Capture screenshots and test artifacts on failure.
- [ ] Expand browser coverage.
- [ ] Introduce accessibility testing.
- [ ] Improve CI reporting and diagnostics.
- [ ] Add measurable test coverage reporting.

---

## 13. Limitations and Responsible Use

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

## 14. About This Project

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
