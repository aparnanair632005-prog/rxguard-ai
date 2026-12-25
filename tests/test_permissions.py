import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.permissions import has_permission


def test_admin_can_manage_users() -> None:
    assert has_permission("admin", "manage_users") is True


def test_pharmacist_cannot_manage_users() -> None:
    assert has_permission("Pharmacist", "manage_stock") is True
    assert has_permission("Pharmacist", "manage_users") is False


def test_viewer_is_read_only() -> None:
    assert has_permission("viewer", "view_inventory") is True
    assert has_permission("viewer", "dispense") is False
    assert has_permission("unknown_role", "view_inventory") is False


if __name__ == "__main__":
    test_admin_can_manage_users()
    test_pharmacist_cannot_manage_users()
    test_viewer_is_read_only()
    print("All 3 permission tests passed!")