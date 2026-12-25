import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analytics.reorder_check import forecast_reorder


def test_low_stock_triggers_reorder() -> None:
    result = forecast_reorder(current_stock=40, avg_daily_dispensed=12.0)
    assert result["needs_reorder"] is True


def test_healthy_stock_no_reorder() -> None:
    result = forecast_reorder(current_stock=240, avg_daily_dispensed=8.0)
    assert result["needs_reorder"] is False


def test_zero_usage_safe() -> None:
    result = forecast_reorder(current_stock=15, avg_daily_dispensed=0.0)
    assert result["needs_reorder"] is False


if __name__ == "__main__":
    test_low_stock_triggers_reorder()
    test_healthy_stock_no_reorder()
    test_zero_usage_safe()
    print("All 3 reorder tests passed!")