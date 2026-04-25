pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    triggers {
        cron('H 8 * * 1-5')
    }

    environment {
        PYTHON = 'python'
        VENV_PYTHON = '.venv\\Scripts\\python.exe'
        PIP_INDEX_URL = 'https://pypi.tuna.tsinghua.edu.cn/simple'
        API_BASE_URL = 'https://fakerestapi.azurewebsites.net'
        PYTEST_ARGS = '-s --alluredir=report --clean-alluredir --junitxml=report/junit.xml'
    }

    stages {
        stage('拉取代码') {
            steps {
                checkout scm
            }
        }

        stage('准备环境') {
            steps {
                bat "${PYTHON} -m venv .venv"
                bat "${VENV_PYTHON} -m pip install --upgrade pip -i ${PIP_INDEX_URL}"
                bat "${VENV_PYTHON} -m pip install -r requirements.txt -i ${PIP_INDEX_URL}"
            }
        }

        stage('执行测试') {
            steps {
                bat "${VENV_PYTHON} -m pytest script/ ${PYTEST_ARGS}"
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'report/junit.xml'
            allure includeProperties: false,
                   jdk: '',
                   results: [[path: 'report']]
            archiveArtifacts artifacts: 'report/**/*, allure-report/**/*, log/**/*', allowEmptyArchive: true
        }
        failure {
            echo '测试执行失败，请检查测试报告！'
        }
        success {
            echo '全部测试用例执行通过！'
        }
    }
}

