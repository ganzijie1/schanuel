from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT.parent / "sources" / "rh-lean-roadmap" / "docs" / "src" / "book" / "main.tex"
REPORT = ROOT / "RH-BOOK-PART-IV-V-SAME-OBJECT-SLOPE-AUDIT.md"

assert BOOK.is_file()
assert REPORT.is_file()

source = BOOK.read_text(encoding="utf-8")
for anchor in (
    "Gluing row lattices across Hecke",
    "The pairing after division",
    "Slope change and the data for step 5",
    "A slope bound for families of maps",
    "Four terms and the square-root bound",
):
    assert anchor in source

text = REPORT.read_text(encoding="utf-8")
for anchor in (
    "Theorem 18.4",
    "Proposition 18.8",
    "Proposition 19.2",
    "Theorem 20.16",
    "Theorem 23.7",
    "Theorem 25.12",
    "same divided column lattice",
    "RH_COMMON_DUAL_DIVISION: EXTRACTED",
    "COMMONROY_REALIZATION: OPEN",
    "SCHANUEL_GATE_I: OPEN",
):
    assert anchor in text

print("RH_BOOK_PART_IV_V_SAME_OBJECT_SLOPE: PASS")
print("COMMONROY_REALIZATION: OPEN")
print("SCHANUEL_GATE_I: OPEN")
