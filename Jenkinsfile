pipeline {
    agent any

    options {
        // Retain recent build history and limit archived build artifacts.
        buildDiscarder(logRotator(numToKeepStr: '20', artifactNumToKeepStr: '10'))
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat 'python --version'
                bat 'python -m pip --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    if not exist .venv python -m venv .venv
                    .venv\\Scripts\\python -m pip install --upgrade pip
                    .venv\\Scripts\\python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Application Validation') {
            steps {
                bat '.venv\\Scripts\\python -c "from app import create_app; app=create_app(); print(app.url_map)"'
            }
        }

        stage('Test Multiple Configurations') {
            matrix {
                axes {
                    axis {
                        name 'APP_CONFIG'
                        values 'development', 'testing'
                    }
                }
                stages {
                    stage('Run Pytest') {
                        steps {
                            bat '''
                                if not exist reports mkdir reports
                                .venv\\Scripts\\python -m pytest tests ^
                                  --junitxml=reports\\junit-%APP_CONFIG%.xml ^
                                  --html=reports\\pytest-%APP_CONFIG%.html ^
                                  --self-contained-html
                            '''
                        }
                    }
                }
            }
        }

        stage('Prepare Build Artifact') {
            steps {
                bat '''
                    if not exist artifacts mkdir artifacts
                    powershell -NoProfile -ExecutionPolicy Bypass -Command ^
                      "Compress-Archive -Path app,run.py,requirements.txt,README.md -DestinationPath artifacts\\inventory-app.zip -Force"
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/junit-*.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/*,artifacts/*', allowEmptyArchive: true
        }
    }
}
