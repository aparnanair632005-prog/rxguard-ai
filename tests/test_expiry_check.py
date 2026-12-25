from datetime import date
import sys
from pathlib import Path

# Make sure Python can find analytics/expiry_check.py
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analytics.expiry_check import check_expiry


def test_expired_medicine() -> None:
    assert check_expiry(date(2026, 12, 10), today=date(2026, 12, 25)) == "expired"


def test_expiring_soon_medicine() -> None:
    assert check_expiry(date(2027, 1, 10), today=date(2026, 12, 25)) == "expiring_soon"


def test_ok_medicine() -> None:
    assert check_expiry(date(2027, 6, 1), today=date(2026, 12, 25)) == "ok"


if __name__ == "__main__":
    test_expired_medicine()
    test_expiring_soon_medicine()
    test_ok_medicine()
    print("All 3 expiry tests passed!")