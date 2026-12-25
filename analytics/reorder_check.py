def forecast_reorder(
    current_stock: int,
    avg_daily_dispensed: float,
    lead_time_days: int = 7,
    safety_days: int = 5,
) -> dict[str, int | float | bool]:
    """Estimate days of stock left and whether a reorder is needed."""
    if current_stock < 0 or avg_daily_dispensed < 0:
        raise ValueError("Stock and daily usage must be zero or positive.")

    if avg_daily_dispensed == 0:
        return {
            "days_of_cover": 9999,
            "reorder_point_units": 0,
            "needs_reorder": False,
        }

    days_of_cover = current_stock / avg_daily_dispensed
    reorder_point_units = int((lead_time_days + safety_days) * avg_daily_dispensed)
    needs_reorder = current_stock <= reorder_point_units

    return {
        "days_of_cover": round(days_of_cover, 1),
        "reorder_point_units": reorder_point_units,
        "needs_reorder": needs_reorder,
    }


if __name__ == "__main__":
    medicines = [
        ("Paracetamol 500mg", 40, 12.0),
        ("Amoxicillin 250mg", 240, 8.0),
        ("Cetirizine 10mg", 15, 0.0),
    ]

    for name, stock, daily_use in medicines:
        result = forecast_reorder(stock, daily_use)
        print(f"{name}: {result}")