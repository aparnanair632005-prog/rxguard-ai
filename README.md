# RxGuard AI

A modular, test-driven pharmacy management and predictive inventory alerting system built with Python, Docker, and Jenkins CI.

## Features
- **Expiry Monitoring (`analytics/expiry_check.py`)**: Flags medicines as `expired`, `expiring_soon`, or `ok` based on remaining shelf life.
- **Stock Reorder Forecasting (`analytics/reorder_check.py`)**: Estimates days of stock cover and reorder points from daily dispensed averages.
- **Consolidated Inventory Alerts (`analytics/inventory_report.py`)**: Combines expiry status and reorder signals into actionable alerts.
- **Prescription Text Parser (`ai_pipeline/prescription_parser.py`)**: Offline-friendly regex parser that extracts medicine names, dosages, and quantities from prescription lines.
- **Role-Based Access Control (`app/permissions.py`)**: Enforces permissions for `admin`, `pharmacist`, and `viewer` roles.
- **Dashboard Service Payload (`app/service.py`)**: Returns a role-gated, JSON-ready summary combining alerts and parsed prescriptions.

## Project Structure
```text
rxguard-ai/
├── ai_pipeline/
│   └── prescription_parser.py
├── analytics/
│   ├── expiry_check.py
│   ├── reorder_check.py
│   └── inventory_report.py
├── app/
│   ├── permissions.py
│   └── service.py
├── docs/
│   └── devops_notes.md
├── tests/
│   ├── test_expiry_check.py
│   ├── test_reorder_check.py
│   ├── test_inventory_report.py
│   ├── test_prescription_parser.py
│   ├── test_permissions.py
│   └── test_service.py
├── Dockerfile
├── Jenkinsfile
└── README.md