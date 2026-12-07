# Inventory Management System
### Automated Continuous Integration using Jenkins

## Project Overview

A Python-based Inventory Management System developed using Flask REST API and integrated with Jenkins for Continuous Integration (CI).

This project automates the software build and testing workflow by integrating GitHub with Jenkins, enabling automated source code checkout, dependency installation, application validation, test execution, report generation, and build artifact archiving.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | REST API framework |
| Pytest | Automated testing |
| Git & GitHub | Source code management |
| Jenkins | CI pipeline automation |
| Windows | Build execution environment |

## Application Features

- Create and manage inventory items.
- Retrieve inventory records.
- Update product quantities.
- Delete inventory records.
- Validate user inputs.
- Handle invalid API requests.

## Project Structure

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
├── artifacts/
│
├── run.py
├── requirements.txt
├── pytest.ini
├── Jenkinsfile
├── README.md
└── .gitignore
```

## Jenkins CI Pipeline

The Jenkins pipeline automates the following stages:

| Stage | Description |
|---|---|
| Source Checkout | Retrieves application source code from GitHub |
| Dependency Installation | Creates a Python virtual environment and installs dependencies |
| Application Validation | Validates Flask application initialization |
| Automated Testing | Executes Pytest test cases |
| Configuration Testing | Runs tests under multiple configurations |
| Report Generation | Generates JUnit XML and HTML reports |
| Artifact Archiving | Packages and archives application build outputs |

## Local Setup and Execution

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/Inventory-Management-System.git
cd Inventory-Management-System
```

**2. Create and activate a virtual environment**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Start the application**

```bash
python run.py
```

Application URL: `http://127.0.0.1:5000/`

## Automated Testing

Execute the test suite:

```bash
python -m pytest tests -v
```

Generate test reports:

```bash
python -m pytest tests --junitxml=reports/junit-local.xml --html=reports/pytest-local.html --self-contained-html
```

## Expected CI Deliverables

- Automated Jenkins build execution.
- Successful application validation.
- Pytest execution results.
- JUnit and HTML test reports.
- Archived application package.
- Retained Jenkins build history.

## Project Objective

To implement a reliable and repeatable Continuous Integration workflow using Jenkins, Python, and GitHub, reducing manual testing efforts and improving application build validation.

## Future Enhancements

- MySQL database integration.
- Linux build agent support.
- AWS EC2 deployment.
- Automated build notifications.
- Continuous Deployment (CD) integration.

---

**Project Category:** DevOps | Continuous Integration

**Build Environment:** Windows

**Source Control:** GitHub

**Automation Tool:** Jenkins
