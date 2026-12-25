import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from ai_pipeline.prescription_parser import parse_prescription_line


def test_standard_prescription_line() -> None:
    parsed = parse_prescription_line("Paracetamol 500mg - Qty 15")
    assert parsed["medicine"] == "Paracetamol"
    assert parsed["dosage"] == "500mg"
    assert parsed["quantity"] == 15


def test_spaced_dosage_and_capsules() -> None:
    parsed = parse_prescription_line("Amoxicillin 250 mg x 21 capsules")
    assert parsed["medicine"] == "Amoxicillin"
    assert parsed["dosage"] == "250mg"
    assert parsed["quantity"] == 21


def test_empty_line_safe() -> None:
    assert parse_prescription_line("   ") == {
        "medicine": None,
        "dosage": None,
        "quantity": None,
    }


if __name__ == "__main__":
    test_standard_prescription_line()
    test_spaced_dosage_and_capsules()
    test_empty_line_safe()
    print("All 3 prescription parser tests passed!")