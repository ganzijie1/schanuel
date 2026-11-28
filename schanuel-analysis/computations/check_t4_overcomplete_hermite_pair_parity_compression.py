"""Exact checks for overcomplete Hermite-pair parity compression."""

from fractions import Fraction
from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-OVERCOMPLETE-HERMITE-PAIR-PARITY-COMPRESSION-AUDIT.md"


def hermite_rows(degree: int, nodes: tuple[int, ...]) -> sp.Matrix:
    rows: list[list[int]] = []
    for node in nodes:
        rows.append([node**b for b in range(degree + 1)])
        rows.append([0 if b == 0 else b * node ** (b - 1) for b in range(degree + 1)])
    return sp.Matrix(rows)


def maximum_complete_pairs(rows: sp.Matrix) -> int:
    pair_count = rows.rows // 2
    for size in range(pair_count, -1, -1):
        for labels in combinations(range(pair_count), size):
            selected = [index for label in labels for index in (2 * label, 2 * label + 1)]
            if rows[selected, :].rank() == 2 * size:
                return size
    raise AssertionError("empty family must be independent")


def check_hermite_rank() -> None:
    for degree in range(1, 8):
        for node_count in range(1, (degree + 1) // 2 + 1):
            nodes = tuple(range(2, 2 + node_count))
            matrix = hermite_rows(degree, nodes)
            assert matrix.rank() == 2 * node_count

    base = hermite_rows(5, (2, 3, 5))
    for q in range(1, 5):
        blocked = sp.kronecker_product(sp.eye(q), base)
        assert blocked.rank() == 2 * q * 3


def check_parity_compression() -> None:
    examples = (
        sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]),
        sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 2], [1, 1, 0], [2, 2, 0]]),
        sp.Matrix([[1, 0, 0], [2, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, -1, 0]]),
    )
    for rows in examples:
        k = rows.rows // 2
        rho = rows.rank()
        nu = maximum_complete_pairs(rows)
        assert nu >= rho - k

    # Sharp family: two genuine pairs and two parallel pairs.
    sharp = sp.Matrix(
        [
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 2, 0],
            [0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 3],
        ]
    )
    assert sharp.rank() == 6
    assert maximum_complete_pairs(sharp) == 2
    assert sharp.rank() - sharp.rows // 2 == 2


def check_restriction_bound() -> None:
    # An exact finite model of rank loss T+C from a full paired row system.
    q, node_count, degree = 2, 2, 3
    full = sp.kronecker_product(sp.eye(q), hermite_rows(degree, (2, 5)))
    assert full.shape == (8, 8) and full.det() != 0

    # Lambda then S are coordinate kernels of total codimension three.
    inclusion = sp.zeros(8, 5)
    for index in range(5):
        inclusion[index + 3, index] = 1
    restricted = full * inclusion
    assert restricted.rank() == 5
    assert restricted.rank() >= 2 * q * node_count - 1 - 2
    assert maximum_complete_pairs(restricted) >= restricted.rank() - q * node_count


def check_active_exponents() -> None:
    q_exp = Fraction(6, 5)
    b_exp = Fraction(3, 5)
    t_exp = Fraction(27, 20)
    c_exp = Fraction(17, 10)
    r_exp = Fraction(3, 5)
    kappa = Fraction(11, 20)
    pool_exp = q_exp + kappa
    assert Fraction(1, 2) < kappa < b_exp
    assert pool_exp > max(t_exp, c_exp, r_exp)
    assert pool_exp == Fraction(7, 4)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "nu>=rho-k",
        "nu>=qK-T-C",
        "RankRFilteredHermiteToCleanBoundarySurvival",
        "FULL_POOL_HERMITE_TO_CLEAN_INTERTWINER:              FALSE_BY_RANK",
        "CURRENT_CLEAN_BOUNDARY_OMEGA_NONVANISHING:           OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for phrase in required:
        assert phrase in text


def main() -> None:
    check_hermite_rank()
    check_parity_compression()
    check_restriction_bound()
    check_active_exponents()
    check_report_contract()
    print("T4_OVERCOMPLETE_HERMITE_PAIR_PARITY_COMPRESSION=PASS")
    print("ACTUAL_RETURN_NORMAL_COMPLETE_PAIRS_LOWER_BOUND=qK-T-C")
    print("FULL_POOL_HERMITE_TO_CLEAN_INTERTWINER=FALSE_BY_RANK")
    print("RANK_R_FILTERED_HERMITE_TO_CLEAN_BOUNDARY_SURVIVAL=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
