#!/usr/bin/env python3
"""Low-memory source-anchor check for the Part VI VWin audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
REPORT = ROOT / "RH-BOOK-PART-VI-VWIN-SCHANUEL-AUDIT.md"
BOOK = WORKSPACE / "sources/rh-lean-roadmap/docs/src/book/main.tex"
GUIDE = WORKSPACE / "sources/rh-lean-roadmap/docs/src/reading-guide-zh.tex"
LEAN = WORKSPACE / "anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic"


def require(text, tokens, owner):
    missing = [token for token in tokens if token not in text]
    assert not missing, f"{owner}: missing {missing}"


def main():
    report = REPORT.read_text(encoding="utf-8")
    book = BOOK.read_text(encoding="utf-8")
    guide = GUIDE.read_text(encoding="utf-8")

    require(book, [
        r"\part{Input two: the window bound VWin}",
        r"\chapter{The window bound and its inputs}",
        r"\chapter{Three length bounds}",
        r"\chapter{The cyclotomic tower and a common window}",
        r"\chapter{Summing the plus component by classes}",
        r"\chapter{Automorphic counts and deformation rigidity}",
        r"\chapter{The exponent 401 and the downstream window}",
        r"B_2\log 2+B_-+B_+",
        r"J=2^{R+2}(C_t/\eta)^R",
        r"c_{TO}=28e_P+41=377",
        r"C_t=c_{TO}+24=401",
        r"Then $t\le x^{400}$",
    ], "book")

    require(guide, [
        r"\textsf{VWin}",
        r"\operatorname{length}\Sha_{\ell,k}(E)",
        r"x^{401}",
        r"401",
        r"ShaPlus",
        r"ShaMinus",
        r"rigSp4\_alt",
    ], "guide")

    sources = {
        "ExistsPageN": LEAN / "CharacterBoxes/ExistsPageN.lean",
        "LengthEqAddEigen": LEAN / "AutomorphicVarieties/LengthEqAddEigen.lean",
        "RigSp4": LEAN / (
            "AutomorphicVarieties/ModularityArgument/ThresholdArguments/"
            "DenseThresholdCases/RigSp4.lean"
        ),
        "RankCutoff": LEAN / "CharacterBoxes/EventuallyRankLeRpowOfLtOneDivFiftytwo.lean",
    }
    for name, path in sources.items():
        assert path.is_file(), f"{name}: missing source {path}"

    require(sources["ExistsPageN"].read_text(encoding="utf-8"), [
        "def VVle", "def VWinAt", "def VWin", "VWinAt", "401"
    ], "ExistsPageN")
    require(sources["LengthEqAddEigen"].read_text(encoding="utf-8"), [
        "theorem length_eq_add_eigen", "def ShaPlus", "def ShaMinus",
        "def plusLen", "def minusLen"
    ], "LengthEqAddEigen")
    require(sources["RigSp4"].read_text(encoding="utf-8"), [
        "rigSp4_alt", "RigiditySymplecticFour"
    ], "RigSp4")
    require(sources["RankCutoff"].read_text(encoding="utf-8"), [
        "eventually_rank_le_rpow_of_lt_one_div_fiftytwo", "400"
    ], "RankCutoff")

    require(report, [
        "SchanuelResidualWindow",
        "finite-centre theorem",
        "dyadic budget",
        "negative budget",
        "positive budget",
        "401 is a",
        "It is not an independent",
        "does not prove Schanuel's conjecture",
        "COMMON--ROY TWISTED-COKERNEL OWNER                       OPEN",
        "SCHANUEL SAME-OBJECT ARCHIMEDEAN DOMINATION               OPEN",
    ], "report")

    print("RH_BOOK_PART_VI_VWIN_SCHANUEL_AUDIT: PASS")


if __name__ == "__main__":
    main()
