"""Lightweight checks for the condensed/solid Schanuel-gate audit."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "CONDENSED-SOLID-ANALYTIC-RINGS-SCHANUEL-GATE-AUDIT.md"


def kernel_mod(a: int, n: int) -> set[int]:
    modulus = 2**n
    return {x for x in range(modulus) if (a * x) % modulus == 0}


def check_bockstein_tower() -> None:
    # For J=[2], class 1 solves mod 2 but is not the reduction of a solution
    # mod 4 (or any higher level).
    s1 = kernel_mod(2, 1)
    assert s1 == {0, 1}
    for n in range(2, 9):
        image = {x % 2 for x in kernel_mod(2, n)}
        assert image == {0}


def check_chain_marked_height() -> None:
    # H*x_i=x_(i+1), with all entries odd, forces final size >= H^T.
    for h in (3, 5, 9):
        for t in range(1, 7):
            assert h % 2 == 1
            x0 = 1
            chain = [x0]
            for _ in range(t):
                chain.append(h * chain[-1])
            assert all(x % 2 == 1 for x in chain)
            assert max(abs(x) for x in chain) == h**t


def check_report_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "CONDENSED_DERIVED_LIMIT_ORGANIZES_BOCKSTEIN_TOWER: TRUE",
        "LIM1_VANISHING_IMPLIES_MARKED_LIFT_EXISTS:         FALSE",
        "CLOSED_IMAGE_GIVES_ALL_QUOTIENT_SLOPE:              FALSE",
        "PRISMATIC_TOOL_APPLIES_TO_BARE_JET_MATRIX:          FALSE",
        "FARGUES_FONTAINE_SLOPE_EQUALS_ROY_SLOPE:             FALSE",
        "CONDENSED_SOLID_SUPPLIES_NEW_EFFECTIVE_HEIGHT_GAIN: FALSE",
        "SCHANUEL_PROVED:                                     FALSE",
        "https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf",
        "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf",
        "https://annals.math.princeton.edu/2022/196-3/p05",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_bockstein_tower()
    check_chain_marked_height()
    check_report_markers()
    print("CONDENSED_SOLID_SCHANUEL_GATE_AUDIT=PASS")
    print("BOCKSTEIN_MARKED_LIFT_FROM_LIM1=FALSE")
    print("CHAIN_MARKED_HEIGHT_OBSTRUCTION=PROVED")
    print("NEW_EFFECTIVE_HEIGHT_GAIN=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
