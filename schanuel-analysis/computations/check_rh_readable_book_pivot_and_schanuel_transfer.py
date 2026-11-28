from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BOOK_ROOT = ROOT.parent / "sources" / "rh-lean-roadmap"
REPORT = ROOT / "RH-READABLE-BOOK-PIVOT-AND-SCHANUEL-TRANSFER-AUDIT.md"
PDF = BOOK_ROOT / "docs" / "book.pdf"

assert REPORT.is_file()
assert PDF.is_file()

info = subprocess.check_output(["pdfinfo", str(PDF)], text=True, errors="replace")
pages = int(re.search(r"^Pages:\s+(\d+)$", info, re.MULTILINE).group(1))
assert pages == 1582

commit = subprocess.check_output(
    ["git", "rev-parse", "--short", "HEAD"], cwd=BOOK_ROOT, text=True
).strip()
assert commit == "dd9c165"

text = REPORT.read_text(encoding="utf-8")
for anchor in (
    "495-page main text",
    "Sixty-three proofs",
    "SOURCE_IDENTITY_SEPARATION: VERIFIED",
    "300000 lines in its readable edition and 76000 lines",
    "The Music of the Primes",
    "MASULLO_940_PAGE_ROUTE: EXCLUDED_FALSE_PROOF",
    "Nine-interface map",
    "same-object pipeline",
    "common-dual gluing",
    "AUTHOR_NATIONALITY: UNVERIFIED",
    "SOURCE_SCAN_POLICY: PIVOTED_TO_DEPENDENCY_GUIDED",
    "GATE_I: OPEN",
):
    assert anchor in text

print("RH_READABLE_BOOK_PIVOT: PASS")
print(f"BOOK_PAGES: {pages}")
print(f"BOOK_COMMIT: {commit}")
print("SCHANUEL_GATE_I: OPEN")
