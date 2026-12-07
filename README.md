# Inventory Management System – Jenkins CI Automation

## 1. Project Overview

This project demonstrates Continuous Integration (CI) automation for a Python-based Inventory Management System using Jenkins.

The application is developed using Python and Flask REST API. Developers push code changes to GitHub, and Jenkins automatically fetches the latest source code, installs dependencies, executes automated tests, validates application functionality, generates test reports, and archives build artifacts.

The primary objective is to automate the software testing and build validation process.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend application development |
| Flask | REST API development |
| Pytest | Automated testing |
| pytest-html | HTML test report generation |
| Git | Version control |
| GitHub | Source code repository |
| Jenkins | Continuous Integration automation |
| Windows | Jenkins build environment |
| MySQL | Optional database integration |

## 3. Project Architecture

Developer → GitHub → Jenkins → Source Code Checkout → Dependency Installation → Application Validation → Automated Testing → Test Reports → Artifact Archiving

## 4. Project Folder Structure

```text
Inventory-Management-System/
│
├── app/
│   ├── __init__.py
│   └── routes.py
│
├── tests/
│   ├── test_api.py
│   └── test_inventory.py
│
├── reports/
│
├── artifacts/
│
├── run.py
├── requirements.txt
├── pytest.ini
├── Jenkinsfile
├── README.md
└── .gitignore
```

## 5. Application Features

The Inventory Management System provides the following functionality:

- Add new inventory items.
- View all inventory items.
- Retrieve individual inventory items.
- Update inventory quantities.
- Delete inventory items.
- Validate item names and quantities.
- Handle invalid requests and missing inventory records.

**Note:** The initial application uses in-memory storage. Data resets when the application restarts.

## 6. Application Setup

### Prerequisites

- Python 3.10 or newer
- Git
- Jenkins
- Windows operating system

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Inventory-Management-System.git
```

### Step 2: Navigate to Project Directory

```bash
cd Inventory-Management-System
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Start the Application

```bash
python run.py
```

Application URL:

http://127.0.0.1:5000/

## 7. REST API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | / | Check application status |
| POST | /inventory | Add inventory item |
| GET | /inventory | Retrieve all items |
| GET | /inventory/1 | Retrieve item by ID |
| PUT | /inventory/1 | Update item quantity |
| DELETE | /inventory/1 | Delete inventory item |

### Example Request

POST `/inventory`

```json
{
    "name": "Keyboard",
    "quantity": 10
}
```

## 8. Automated Testing

Pytest is used to execute automated test cases.

Test coverage includes:

- Application health check.
- Inventory item creation.
- Inventory item retrieval.
- Inventory quantity updates.
- Inventory item deletion.
- Invalid item name validation.
- Negative quantity validation.
- Invalid quantity type validation.
- Multiple input configurations.

### Execute Test Cases

```bash
python -m pytest tests -v
```

### Generate JUnit and HTML Reports

```bash
python -m pytest tests -v --junitxml=reports/junit-local.xml --html=reports/pytest-local.html --self-contained-html
```

Generated reports are stored inside the `reports` directory.

## 9. Jenkins CI Pipeline

The Jenkins pipeline automates the following stages:

1. **Checkout:** Fetches source code from GitHub.
2. **Python Validation:** Checks Python and pip versions.
3. **Dependency Installation:** Creates a virtual environment and installs required packages.
4. **Application Validation:** Verifies Flask application initialization and registered routes.
5. **Multiple Configuration Testing:** Executes test cases using development and testing configurations.
6. **Test Report Generation:** Generates JUnit XML and HTML reports.
7. **Artifact Archiving:** Packages the application and archives build outputs.
8. **Build History:** Retains recent Jenkins build records.

The pipeline is defined in the `Jenkinsfile`.

## 10. Build Artifacts

Jenkins archives the following outputs:

- Application ZIP package.
- JUnit XML test reports.
- HTML test reports.

These artifacts can be accessed from individual Jenkins build pages.

## 11. GitHub Integration

GitHub is used to maintain the application source code.

The intended workflow is:

1. Developer modifies application code.
2. Changes are committed to Git.
3. Changes are pushed to GitHub.
4. Jenkins fetches the latest source code.
5. Jenkins executes the CI pipeline.
6. Test results and build artifacts are published.

A GitHub webhook can be configured to trigger Jenkins automatically whenever new code is pushed.

## 12. Project Outcome

This project demonstrates practical implementation of a Jenkins-based Continuous Integration workflow.

It covers source code management, dependency installation, automated testing, application validation, multiple test configurations, test reporting, artifact archiving, and build history management.

## 13. Future Enhancements

- MySQL database integration.
- Linux build agent support.
- Application deployment to AWS EC2.
- Build notifications through email.
- Additional API test coverage.
- Production deployment automation.

---

**Project:** Inventory Management System – Jenkins CI Automation

**Category:** DevOps / Continuous Integration

**Build Environment:** Windows

**Source Control:** GitHub

**CI Tool:** Jenkins
