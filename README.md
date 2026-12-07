# Inventory Management System – Jenkins CI

## Project Overview
A Python Flask-based Inventory Management System integrated with Jenkins for Continuous Integration (CI).

The project automates code checkout, dependency installation, application testing, report generation, and build artifact archiving whenever code is updated.

## Technologies Used
- Python
- Flask
- Jenkins
- Git & GitHub
- Pytest
- Windows

## Project Features
- Add new inventory items
- View all inventory items
- Search items by ID
- Update item quantities
- Delete inventory items
- Automated application testing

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
└── README.md
```

## Run the Application

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python run.py
```

Open in your browser:

```text
http://127.0.0.1:5000/
```

## Run Tests

Execute the test cases:

```bash
pytest -v
```

## Jenkins CI Pipeline

The Jenkins pipeline automates the following stages:

1. **Source Code Checkout** – Fetches the latest code from GitHub.
2. **Dependency Installation** – Installs required Python packages.
3. **Application Validation** – Checks the application.
4. **Automated Testing** – Runs tests under multiple configurations.
5. **Test Reports** – Generates test reports.
6. **Build Artifacts** – Packages and archives project files.

## Project Outcome

Successfully implemented a Jenkins CI pipeline that automates application testing, generates test reports, and stores build artifacts.

This project demonstrates practical experience with Python application development, GitHub integration, Jenkins automation, and CI workflows.
