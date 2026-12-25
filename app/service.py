from datetime import date
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from ai_pipeline.prescription_parser import parse_prescription_line
from analytics.inventory_report import build_medicine_alert
from app.permissions import has_permission


def get_dashboard_payload(
    role: str,
    inventory_rows: list[tuple[str, date, int, float]],
    prescription_lines: list[str],
    today: date | None = None,
) -> dict[str, object]:
    """Return a role-gated summary payload for inventory alerts and parsed prescriptions."""
    if not has_permission(role, "view_inventory"):
        return {
            "authorized": False,
            "role": role,
            "alerts": [],
            "parsed_prescriptions": [],
        }

    alerts = [
        build_medicine_alert(name, exp_date, stock, daily_use, today=today)
        for name, exp_date, stock, daily_use in inventory_rows
    ]
    parsed_prescriptions = [
        parse_prescription_line(line) for line in prescription_lines
    ]

    return {
        "authorized": True,
        "role": role.strip().lower(),
        "can_dispense": has_permission(role, "dispense"),
        "alerts": alerts,
        "parsed_prescriptions": parsed_prescriptions,
    }


if __name__ == "__main__":
    sample_inventory = [
        ("Paracetamol 500mg", date(2027, 6, 1), 40, 12.0),
        ("Amoxicillin 250mg", date(2027, 1, 10), 240, 8.0),
    ]
    sample_rx = [
        "Paracetamol 500mg - Qty 15",
        "Amoxicillin 250 mg x 21 capsules",
    ]
    payload = get_dashboard_payload("pharmacist", sample_inventory, sample_rx, today=date(2026, 12, 25))
    print(json.dumps(payload, indent=2, default=str))