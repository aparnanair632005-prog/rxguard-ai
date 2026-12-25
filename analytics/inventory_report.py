from datetime import date
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analytics.expiry_check import check_expiry
from analytics.reorder_check import forecast_reorder


def build_medicine_alert(
    name: str,
    expiry_date: date,
    current_stock: int,
    avg_daily_dispensed: float,
    today: date | None = None,
) -> dict[str, object]:
    """Combine expiry status and reorder forecast for a single medicine."""
    expiry_status = check_expiry(expiry_date, today=today)
    stock_info = forecast_reorder(current_stock, avg_daily_dispensed)

    action_needed = expiry_status != "ok" or bool(stock_info["needs_reorder"])

    return {
        "medicine": name,
        "expiry_status": expiry_status,
        "days_of_cover": stock_info["days_of_cover"],
        "needs_reorder": stock_info["needs_reorder"],
        "action_needed": action_needed,
    }


if __name__ == "__main__":
    sample_today = date(2026, 12, 25)
    inventory = [
        ("Paracetamol 500mg", date(2027, 6, 1), 40, 12.0),
        ("Amoxicillin 250mg", date(2027, 1, 10), 240, 8.0),
        ("Cetirizine 10mg", date(2027, 8, 15), 150, 5.0),
    ]

    for name, exp_date, stock, daily_use in inventory:
        report = build_medicine_alert(name, exp_date, stock, daily_use, today=sample_today)
        print(report)