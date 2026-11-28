"""Exact certificates for support recurrence and forced window expansion."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-SUPPORT-RECURRENCE-AND-WINDOW-EXPANSION.md"
q = sp.symbols("q")
RING = sp.GF(2).poly_ring(q)


def bit(value: int, order: int) -> int:
    return (1, value & 1, (value * (value - 1) // 2) & 1)[order]


def supported(row: int, column: int) -> bool:
    j, a = divmod(row, 3)
    m, k = divmod(column, 3)
    return bool(bit(m, a) & bit(j, k))


def verify_permutation(n: int, permutation: list[int]) -> None:
    assert len(permutation) == 3 * n
    assert sorted(permutation) == list(range(3 * n))
    assert all(supported(row, column) for row, column in enumerate(permutation))


BASE_MATCHINGS = {
    3: [0, 3, 6, 1, 4, 7, 2, 5, 8],
    4: [0, 3, 9, 1, 10, 7, 5, 11, 8, 2, 4, 6],
    6: [12, 15, 9, 13, 16, 10, 14, 17, 11, 2, 5, 8, 0, 3, 6, 1, 4, 7],
    9: [24, 21, 18, 1, 22, 19, 26, 17, 23, 13, 4, 8, 12, 15, 9,
        25, 16, 10, 14, 11, 20, 2, 5, 7, 0, 3, 6],
}

# Columns 3*m+k, ordered by the twelve new rows (n+s,a).  The table key is
# n mod 4.  Periodicity makes each table valid for every n in its class.
BOUNDARY_MATCHINGS = {
    0: [0, 3, 9, 1, 10, 7, 5, 11, 8, 2, 4, 6],
    1: [1, 10, 7, 3, 5, 11, 2, 4, 8, 0, 9, 6],
    2: [2, 11, 8, 1, 5, 10, 0, 3, 9, 7, 4, 6],
    3: [2, 4, 11, 0, 3, 9, 1, 10, 7, 8, 5, 6],
}


def lift_matching(n: int, permutation: list[int]) -> list[int]:
    verify_permutation(n, permutation)
    shifted = [column + 12 for column in permutation]
    boundary = BOUNDARY_MATCHINGS[n % 4]
    answer = shifted + boundary
    verify_permutation(n + 4, answer)
    return answer


def check_all_order_support_recurrence() -> None:
    for n, permutation in BASE_MATCHINGS.items():
        verify_permutation(n, permutation)

    # The boundary tables are identities on residue classes, not samples:
    # support depends only on j mod 4 and m mod 4.
    for residue, columns in BOUNDARY_MATCHINGS.items():
        assert sorted(columns) == list(range(12))
        for local_row, column in enumerate(columns):
            j = residue + local_row // 3
            a = local_row % 3
            m, k = divmod(column, 3)
            assert bit(m, a) & bit(j, k)

    # Exercise several induction steps in every base class.
    for base_n, base in BASE_MATCHINGS.items():
        n, current = base_n, base
        for _ in range(6):
            current = lift_matching(n, current)
            n += 4


def check_masked_monge_identity() -> None:
    for j1 in range(8):
        for j2 in range(j1 + 1, 8):
            for m1 in range(8):
                for m2 in range(m1 + 1, 8):
                    difference = j1 * m1 + j2 * m2 - j1 * m2 - j2 * m1
                    assert difference == (j2 - j1) * (m2 - m1) > 0
                    for a in range(3):
                        for k in range(3):
                            original = bit(m1, a) & bit(j1, k)
                            original &= bit(m2, a) & bit(j2, k)
                            if original:
                                assert bit(m2, a) & bit(j1, k)
                                assert bit(m1, a) & bit(j2, k)


def check_n5_hall_defect() -> None:
    rows = {(0, 1), (0, 2), (4, 1), (4, 2)}
    neighbors = {
        (m, k)
        for j, a in rows
        for m in range(5)
        for k in range(3)
        if bit(m, a) & bit(j, k)
    }
    assert neighbors == {(1, 0), (2, 0), (3, 0)}
    assert len(neighbors) == 3 < len(rows)


def rows_for(row_groups, columns):
    return [
        [
            q ** (j * m) if bit(m, a) & bit(j, k) else 0
            for m, k in columns
        ]
        for j in row_groups
        for a in range(3)
    ]


def polynomial_order(rows) -> int | None:
    size = len(rows)
    matrix = DomainMatrix(
        [[RING.from_sympy(entry) for entry in row] for row in rows],
        (size, size),
        RING,
    )
    poly = sp.Poly(RING.to_sympy(matrix.det()), q, modulus=2)
    if poly.is_zero:
        return None
    return min(monomial[0] for monomial, _ in poly.terms())


def check_window_counterexamples() -> None:
    n = 10
    mu = n * (n - 1) * (n - 2) // 2 + n + 7
    assert mu == 377

    # A supported matching at candidate cost whose high four row blocks use
    # (5,2).  Columns are encoded by 3*m+k and ordered by rows 3*j+a.
    permutation = [
        24, 27, 21, 25, 28, 22, 26, 29, 23, 20,
        16, 19, 12, 15, 18, 13, 10, 9, 14, 17,
        11, 2, 5, 8, 0, 3, 6, 1, 4, 7,
    ]
    verify_permutation(n, permutation)
    cost = sum((row // 3) * (column // 3) for row, column in enumerate(permutation))
    assert cost == mu
    high_columns = {divmod(column, 3) for column in permutation[3 * (n - 4):]}
    assert (5, 2) in high_columns

    # A genuine nonzero Laplace state outside m=3,4 at excess three.
    base = [(m, k) for m in range(3) for k in range(3)]
    state = [(3, 1), (3, 2), (5, 2)]
    boundary_order = polynomial_order(rows_for(range(6, 10), base + state))
    complement = [
        (m, k)
        for m in range(3, 10)
        for k in range(3)
        if (m, k) not in state
    ]
    core_order = polynomial_order(rows_for(range(6), complement))
    assert boundary_order == 139
    assert core_order == 241
    assert boundary_order + core_order == mu + 3


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "support recurrence G_n -> G_(n+4)                  PROVED ALL ORDER",
        "cost-only exclusion to m<=4                        REFUTED AT N=10",
        "twenty-state closure through excess three           REFUTED",
        "necessary inclusion of an m=5 state at excess 3    PROVED",
        "BinaryDoubleHasseStrictness                         OPEN",
        "Schanuel                                            NOT CLAIMED",
    ):
        assert token in text


def main() -> None:
    check_masked_monge_identity()
    check_all_order_support_recurrence()
    check_n5_hall_defect()
    check_window_counterexamples()
    check_report_contract()
    print(
        "A2 support recurrence/window expansion passed: all-order support "
        "poisedness except n=5; m=3,4 states fail to close through excess 3."
    )


if __name__ == "__main__":
    main()
