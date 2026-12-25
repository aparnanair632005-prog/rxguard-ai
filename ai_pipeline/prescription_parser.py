import re


def parse_prescription_line(line: str) -> dict[str, str | int | None]:
    """Extract medicine name, dosage, and quantity from a prescription line."""
    cleaned = " ".join(line.strip().split())
    if not cleaned:
        return {"medicine": None, "dosage": None, "quantity": None}

    dosage_match = re.search(r"\b(\d+(?:\.\d+)?\s*(?:mg|mcg|g|ml))\b", cleaned, re.IGNORECASE)
    qty_match = re.search(
        r"\b(?:qty|x)\s*(\d+)\b|\b(\d+)\s*(?:tabs?|capsules?|caps)\b",
        cleaned,
        re.IGNORECASE,
    )

    dosage = dosage_match.group(1).replace(" ", "").lower() if dosage_match else None
    quantity = int(qty_match.group(1) or qty_match.group(2)) if qty_match else None

    medicine_part = cleaned
    if dosage_match:
        medicine_part = medicine_part[: dosage_match.start()]
    medicine = medicine_part.strip(" -:,") or None

    return {
        "medicine": medicine,
        "dosage": dosage,
        "quantity": quantity,
    }


if __name__ == "__main__":
    samples = [
        "Paracetamol 500mg - Qty 15",
        "Amoxicillin 250 mg x 21 capsules",
        "Cetirizine 10mg",
    ]

    for sample in samples:
        print(parse_prescription_line(sample))