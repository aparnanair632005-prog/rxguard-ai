ROLE_PERMISSIONS: dict[str, set[str]] = {
    "admin": {"view_inventory", "dispense", "manage_stock", "manage_users"},
    "pharmacist": {"view_inventory", "dispense", "manage_stock"},
    "viewer": {"view_inventory"},
}


def has_permission(role: str, action: str) -> bool:
    """Return True if the given role is allowed to perform the action."""
    normalized_role = role.strip().lower()
    allowed_actions = ROLE_PERMISSIONS.get(normalized_role, set())
    return action in allowed_actions