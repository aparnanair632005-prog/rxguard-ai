from datetime import date


def check_expiry(expiry_date: date, today: date | None = None, warn_days: int = 30) -> str:
    """Return 'expired', 'expiring_soon', or 'ok' based on remaining days."""
    reference_day = today or date.today()
    days_left = (expiry_date - reference_day).days

    if days_left < 0:
        return "expired"
    if days_left <= warn_days:
        return "expiring_soon"
    return "ok"


if __name__ == "__main__":
    sample_today = date(2026, 12, 25)
    samples = [
        ("Paracetamol Batch A", date(2026, 12, 10)),
        ("Amoxicillin Batch B", date(2027, 1, 10)),
        ("Cetirizine Batch C", date(2026, 9, 1)),
    ]

    for medicine, exp_date in samples:
        status = check_expiry(exp_date, today=sample_today)
        print(f"{medicine}: {status}")