pipeline {
    agent any

    stages {
        stage('Check Python') {
            steps {
                sh 'python3 --version || python --version'
            }
        }
        stage('Run Tests') {
            steps {
                sh 'python3 tests/test_expiry_check.py || python tests/test_expiry_check.py'
                sh 'python3 tests/test_reorder_check.py || python tests/test_reorder_check.py'
                sh 'python3 tests/test_inventory_report.py || python tests/test_inventory_report.py'
                sh 'python3 tests/test_prescription_parser.py || python tests/test_prescription_parser.py'
                sh 'python3 tests/test_permissions.py || python tests/test_permissions.py'
                sh 'python3 tests/test_service.py || python tests/test_service.py'
            }
        }
        stage('Run Sample Alert Report') {
            steps {
                sh 'python3 analytics/inventory_report.py || python analytics/inventory_report.py'
            }
        }
    }
}