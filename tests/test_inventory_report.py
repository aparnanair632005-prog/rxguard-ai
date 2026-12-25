from datetime import date
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analytics.inventory_report import build_medicine_alert


def test_low_stock_triggers_action_needed() -> None:
    report = build_medicine_alert(
        name="Paracetamol 500mg",
        expiry_date=date(2027, 6, 1),
        current_stock=40,
        avg_daily_dispensed=12.0,
        today=date(2026, 12, 25),
    )
    assert report["expiry_status"] == "ok"
    assert report["needs_reorder"] is True
    assert report["action_needed"] is True


def test_expiring_soon_triggers_action_needed() -> None:
    report = build_medicine_alert(
        name="Amoxicillin 250mg",
        expiry_date=date(2027, 1, 10),
        current_stock=240,
        avg_daily_dispensed=8.0,
        today=date(2026, 12, 25),
    )
    assert report["expiry_status"] == "expiring_soon"
    assert report["action_needed"] is True


def test_healthy_medicine_no_action_needed() -> None:
    report = build_medicine_alert(
        name="Cetirizine 10mg",
        expiry_date=date(2027, 8, 15),
        current_stock=150,
        avg_daily_dispensed=5.0,
        today=date(2026, 12, 25),
    )
    assert report["expiry_status"] == "ok"
    assert report["needs_reorder"] is False
    assert report["action_needed"] is False


if __name__ == "__main__":
    test_low_stock_triggers_action_needed()
    test_expiring_soon_triggers_action_needed()
    test_healthy_medicine_no_action_needed()
    print("All 3 inventory report tests passed!")