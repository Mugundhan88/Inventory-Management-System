# Inventory Management System – Jenkins CI Project

A beginner-friendly Python Flask REST API for practicing Continuous Integration with Jenkins.

## Features
- Create, list, retrieve, update and delete inventory items.
- Validate item names and quantities.
- Automated API and input-validation tests using pytest.
- JUnit XML and self-contained HTML test reports.
- Jenkins pipeline with Windows batch commands.
- Two test configurations: development and testing.
- Archived application ZIP and test reports.
- Jenkins build retention settings.

## Requirements
- Python 3.10 or newer
- Git
- Jenkins with a Windows agent and Python on PATH

## Run locally on Windows
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```
Open http://127.0.0.1:5000/ to check the API.

## Run tests
```powershell
New-Item -ItemType Directory -Force reports
python -m pytest tests --junitxml=reports/junit-local.xml --html=reports/pytest-local.html --self-contained-html
```

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Health/status check |
| POST | `/inventory` | Add an item |
| GET | `/inventory` | List all items |
| GET | `/inventory/<id>` | Get one item |
| PUT | `/inventory/<id>` | Update quantity |
| DELETE | `/inventory/<id>` | Delete an item |

Example POST JSON: `{"name": "Keyboard", "quantity": 10}`

## Jenkins setup
1. Push this project to a GitHub repository.
2. Create a Jenkins Pipeline job and choose **Pipeline script from SCM**.
3. Select Git, enter the GitHub repository URL and branch, and set Script Path to `Jenkinsfile`.
4. Ensure the Jenkins agent is Windows and Python is available on PATH.
5. Run the job.
6. Configure a GitHub webhook separately to trigger builds automatically on pushes.

## Notes
- This starter version uses in-memory storage; data resets when the Flask process restarts.
- The matrix runs the same tests under two named configurations; it does not create separate databases.
- The Jenkinsfile uses Windows batch commands.
- GitHub webhook and Jenkins credentials are configured outside this repository.
