"""Low-memory anchors for the readable-book Part III methodology audit."""

from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT.parent / "sources" / "rh-lean-roadmap"
PDF = BOOK / "docs" / "book.pdf"
SOURCE = BOOK / "docs" / "src" / "book" / "main.tex"
REPORT = ROOT / "RH-BOOK-PART-III-THETA-MULTIPLICITY-SCHANUEL-AUDIT.md"


def read_slice(path: Path, first: int, last: int) -> str:
    """Read one inclusive one-based line interval without retaining the file."""
    selected = []
    with path.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            if number > last:
                break
            if number >= first:
                selected.append(line)
    return "".join(selected)


assert PDF.is_file()
assert SOURCE.is_file()
assert REPORT.is_file()

info = subprocess.check_output(
    ["pdfinfo", str(PDF)], text=True, errors="replace"
)
pages_match = re.search(r"^Pages:\s+(\d+)$", info, re.MULTILINE)
assert pages_match and int(pages_match.group(1)) == 1582

part_three = read_slice(SOURCE, 3763, 6030)
for anchor in (
    r"\part{Divisibility from one theta lift}",
    r"\chapter{The local kernel and the differential operator}",
    r"\begin{theorem}[The explicit odd-power phase]",
    r"\begin{lemma}[The factorial bound for a nonzero pairing]",
    r"\begin{lemma}[The net contribution of three factorial families]",
    r"\begin{theorem}[Frame-jet coefficients of the unscaled kernel]",
    r"\begin{lemma}[Neighbour counting and the one-step Hecke relation]",
    r"\begin{theorem}[The prefix Hecke commutation and its integral coefficients]",
    r"\begin{theorem}[Chain bound with external numerical estimates]",
    r"\begin{theorem}[Global exponents in the local chain]",
):
    assert anchor in part_three, anchor

proofs = read_slice(SOURCE, 28900, 30015)
for anchor in (
    r"\label{prf:B3.08}",
    r"\label{prf:B3.18}",
    r"\label{prf:B3.20}",
    r"\label{prf:B3.21}",
    r"\label{prf:B3.26}",
    r"\label{prf:B3.36}",
    r"\label{prf:B3.38}",
    r"\label{prf:B3.41}",
    r"\label{prf:B3.42}",
    r"\label{prf:B3.45}",
):
    assert anchor in proofs, anchor

report = REPORT.read_text(encoding="utf-8")
for anchor in (
    "physical pages 61--101",
    "determinantal multiplicity extractor",
    "Factorials against formal-group denominators",
    "Why Hecke commutation is the enhancement mechanism",
    "Chain induction and the maximum principle",
    "SchanuelThetaMultiplicityProvider",
    "SCHANUEL_THETA_KERNEL_PROVIDER: OPEN",
    "GATE_I: OPEN",
    "SCHANUEL_PROVED: FALSE",
):
    assert anchor in report, anchor

assert "SCHANUEL_PROVED: TRUE" not in report
assert report.count("SCHANUEL_PROVED: FALSE") == 1

print("RH_BOOK_PART_III_THETA_MULTIPLICITY: PASS")
print("PDF_PAGES: 1582")
print("PART_III_SOURCE_LINES: 3763-6030")
print("APPENDIX_PROOF_SLICE: 28900-30015")
print("SCHANUEL_GATE_I: OPEN")
