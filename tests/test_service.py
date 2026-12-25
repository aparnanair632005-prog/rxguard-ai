from datetime import date
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.service import get_dashboard_payload


def test_unauthorized_role_blocked() -> None:
    payload = get_dashboard_payload("guest", [], [], today=date(2026, 12, 25))
    assert payload["authorized"] is False
    assert payload["alerts"] == []


def test_viewer_can_read_but_not_dispense() -> None:
    rows = [("Cetirizine 10mg", date(2027, 8, 15), 150, 5.0)]
    payload = get_dashboard_payload("viewer", rows, ["Cetirizine 10mg - Qty 10"], today=date(2026, 12, 25))
    assert payload["authorized"] is True
    assert payload["can_dispense"] is False
    assert len(payload["alerts"]) == 1
    assert len(payload["parsed_prescriptions"]) == 1


if __name__ == "__main__":
    test_unauthorized_role_blocked()
    test_viewer_can_read_but_not_dispense()
    print("All 2 service tests passed!")