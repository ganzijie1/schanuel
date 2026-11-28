#!/usr/bin/env python3
"""Low-memory anchor check for the Part VIII HypsAlt common-witness audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
REPORT = ROOT / "RH-BOOK-PART-VIII-HYPSALT-COMMON-WITNESS-AUDIT.md"
BOOK = WORKSPACE / "sources/rh-lean-roadmap/docs/src/book/main.tex"
GUIDE = WORKSPACE / "sources/rh-lean-roadmap/docs/src/reading-guide-en.tex"
SRC = WORKSPACE / (
    "anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/"
    "ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries"
)


def require(text, tokens, owner):
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{owner}: missing {missing}"


def main():
    report = REPORT.read_text(encoding="utf-8")
    book = BOOK.read_text(encoding="utf-8")
    guide = GUIDE.read_text(encoding="utf-8")

    require(book, [
        r"\chapter{A common witness for the 46 conditions}",
        r"\chapter{Theta correspondence, test vectors and evaluation}",
        r"\chapter{Covolume bounds}",
        r"\chapter{The definite side and local errors}",
        r"\chapter{Primes in short intervals, masses and counts}",
        r"\chapter{The chain length}",
        r"\begin{definition}[The forty-six conditions on the common data]",
        "Each condition at that point uses the same selected bundle",
        "The same choice supplies both row sides and the columns",
        r"\begin{theorem}[Filling the common record from all rows]",
        r"\begin{theorem}[A common family and selection]",
        r"\begin{theorem}[The twenty-six rows]",
        r"\begin{theorem}[Member and bundle supply on the same extension]",
        r"\begin{theorem}[Matching and proportional theta integrals]",
        r"\begin{definition}[The family covolume bound]",
        r"\begin{theorem}[Covolume bounds on the linked bundles]",
        r"\begin{definition}[Definite rows for the selected bundle]",
        r"\begin{theorem}[The closed family local-error estimate]",
        r"\begin{theorem}[Ranks at a window point]",
    ], "book")

    require(guide, [
        r"\textsf{HypsAlt} is a structure with 46 fields",
        "one and the same",
        "theta correspondence",
        "Siegel--Weil formula",
        "covolumes",
    ], "guide")

    hyps = SRC / "Hyps.lean"
    rows = SRC / "NonemptyHypsOfAllRows.lean"
    top = SRC / "SiegelEisensteinSecondTermHypotheses.lean"
    for path in (hyps, rows, top):
        assert path.is_file(), f"missing source {path}"

    hyps_text = hyps.read_text(encoding="utf-8")
    require(hyps_text, [
        "structure HypsAlt", "RawSel", "selectionBundleOfRawSelection",
        "hRB", "hTw", "hPA", "hLamP", "hDivG", "hDcPtG",
        "selJ", "rRows", "aPt0", "aPtTw", "aPer0", "aPerTw",
        "hInstR", "hU", "hG", "nRest",
    ], "Hyps.lean")

    require(rows.read_text(encoding="utf-8"), [
        "theorem nonempty_hyps_of_allRows_alt",
        "RowL.and", "classSel", "HypsAlt",
    ], "NonemptyHypsOfAllRows.lean")

    require(top.read_text(encoding="utf-8"), [
        "theorem nonempty_hyps_definite_side_of_closed_bound",
        "functionalsSeparate", "evaluation_grid", "rowFun_at_gridA",
        "linked_bundles_l3", "HypsAlt",
    ], "SiegelEisensteinSecondTermHypotheses.lean")

    require(report, [
        "one bundle, not 46 witnesses",
        "Minimal dependency graph",
        "CommonRoyHypsAltLite",
        "Directly portable interface shapes",
        "Essentially unitary/Siegel--Weil",
        "COMMONROY TYPED SINGLE-OBJECT RECORD                    OPEN",
        "GATE I / SCHANUEL                                       OPEN",
        "not an independent verification of RH",
        "does not prove Schanuel's conjecture",
    ], "report")

    print("RH_BOOK_PART_VIII_HYPSALT_COMMON_WITNESS_AUDIT: PASS")


if __name__ == "__main__":
    main()
