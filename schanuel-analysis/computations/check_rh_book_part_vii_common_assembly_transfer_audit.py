#!/usr/bin/env python3
"""Low-memory anchor check for the Chapters 26--32 assembly audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
REPORT = ROOT / "RH-BOOK-PART-VII-COMMON-ASSEMBLY-TRANSFER-AUDIT.md"
BOOK = WORKSPACE / "sources/rh-lean-roadmap/docs/src/book/main.tex"
GUIDE = WORKSPACE / "sources/rh-lean-roadmap/docs/src/reading-guide-en.tex"
GREEN = WORKSPACE / "anthropic-rh-grh/lean-source/src/Development/AbelianVarietyTheory"


def require(text, tokens, owner):
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{owner}: missing {missing}"


def main():
    report = REPORT.read_text(encoding="utf-8")
    book = BOOK.read_text(encoding="utf-8")
    guide = GUIDE.read_text(encoding="utf-8")

    require(book, [
        r"\part{Input two: the window bound VWin}",
        r"\chapter{Three length bounds}",
        r"\chapter{The cyclotomic tower and a common window}",
        r"\chapter{Automorphic counts and deformation rigidity}",
        r"\chapter{The exponent 401 and the downstream window}",
        r"\chapter{Green's classification and its use}",
        r"\begin{theorem}[Green's classification]",
        r"\begin{theorem}[Unique labels]",
        r"\begin{theorem}[Squarefree series]",
        r"\begin{theorem}[Arithmetic weights]",
        r"\begin{lemma}[Bad-label weight]",
        r"\begin{definition}[Compatibility of an arithmetic row system]",
        r"\begin{theorem}[Defect bound]",
        r"\begin{theorem}[Closed defect bound]",
        r"\begin{theorem}[Connected families]",
        "division and loss exponents $(e_D,e_L)=(2,0)$",
    ], "book")

    require(guide, [
        r"\textsf{Green}", r"\textsf{VWin}", r"\textsf{HypsAlt}",
        "one and the same", "window bound",
    ], "guide")

    label = GREEN / "Definitions/NonGaloisDescent/LabelDatum.lean"
    regular = GREEN / "Proofs/InertiaEigenvalues/GreenCuspidalCharsByRegularCharsProof.lean"
    bridge = GREEN / "Proofs/InertiaEigenvalues/SumRangeEqRoots.lean"
    for path in (label, regular, bridge):
        assert path.is_file(), f"missing source {path}"

    require(label.read_text(encoding="utf-8"), [
        "structure LabelDatum", "def Green", "IsPrimeLab", "IsCuspOf"
    ], "LabelDatum")
    require(regular.read_text(encoding="utf-8"), [
        "greenRegularCharacters_holds", "GreenRegularCharacters"
    ], "GreenRegularCharacters")
    require(bridge.read_text(encoding="utf-8"), [
        "theorem green_of_regular", "GlobalTheory.GLq.Green"
    ], "GreenBridge")

    for prior in (
        ROOT / "RH-BOOK-PART-VI-VWIN-SCHANUEL-AUDIT.md",
        ROOT / "RH-BOOK-PART-VIII-HYPSALT-COMMON-WITNESS-AUDIT.md",
    ):
        assert prior.is_file(), f"missing prerequisite audit {prior}"

    require(report, [
        "CommonRoyResidualWindow",
        "CommonRoyFiniteLabelSeries",
        "CommonRoyHypsAltLite",
        "Common selection is intersection before choice",
        "Same-bundle assembly contract",
        "Automorphic/arithmetic-specific suppliers",
        "COMMONROYHYPSALTLITE CONSTRUCTOR                        OPEN",
        "GATE I / SCHANUEL                                       OPEN",
        "not an independent verification of RH",
        "does not prove",
        "Schanuel's conjecture",
    ], "report")

    print("RH_BOOK_PART_VII_COMMON_ASSEMBLY_TRANSFER_AUDIT: PASS")


if __name__ == "__main__":
    main()
