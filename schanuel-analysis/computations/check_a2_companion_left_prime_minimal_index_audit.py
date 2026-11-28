"""Low-memory checks for the A=2 companion-pencil audit.

The bounded computations in this file are regression evidence.  They do not
prove left primeness for every B.
"""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-COMPANION-LEFT-PRIME-AND-MINIMAL-INDEX-AUDIT.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from distributed_selector_right_inverse import linearized_matrix


def check_dual_orbit_identity(B: int = 3) -> None:
    """Check <left vector, column(m,k)> = D^k F(2^m,m*lambda)."""

    lam, R, T = sp.symbols("lambda R T")
    abc = [sp.symbols(f"a{j} b{j} c{j}") for j in range(B + 1)]
    F = sum(
        R**j * (abc[j][0] + abc[j][1] * T + abc[j][2] * T**2)
        for j in range(B + 1)
    )

    def D(poly: sp.Expr) -> sp.Expr:
        return sp.expand(R * sp.diff(poly, R) + sp.diff(poly, T))

    derivatives = [F]
    for _ in range(2):
        derivatives.append(D(derivatives[-1]))

    for m in range(B + 3):
        for k in range(3):
            orbit_value = derivatives[k].subs({R: 2**m, T: m * lam})
            direct = 0
            for j, (a, b, c) in enumerate(abc):
                local = a + b * T + c * T**2
                for _ in range(k):
                    local = sp.expand(j * local + sp.diff(local, T))
                direct += 2 ** (m * j) * local.subs(T, m * lam)
            assert sp.expand(orbit_value - direct) == 0


def leading_rank(B: int, s: int) -> int:
    """Rank of the highest-row-degree coefficient matrix."""

    n = B + 1
    rows = []
    for j in range(n):
        for r in range(3):
            rows.append(
                [
                    2 ** (m * j) * m**r * j**k
                    for m in range(n + s)
                    for k in range(3)
                ]
            )
    return fmpz_mat(rows).rank()


def minimal_indices(B: int, s: int) -> list[int]:
    """Recover bounded right minimal indices from nullity increments."""

    expected = 3 * s
    previous_nullity = 0
    previous_increment = 0
    indices: list[int] = []

    for degree in range(2 * B + 6):
        matrix = fmpz_mat(linearized_matrix(2, B, B + 1 + s, 3, degree))
        nullity = matrix.ncols() - matrix.rank()
        increment = nullity - previous_nullity
        indices.extend([degree] * (increment - previous_increment))
        previous_nullity = nullity
        previous_increment = increment
        if len(indices) == expected:
            return indices

    raise AssertionError(f"did not recover all {expected} indices for B={B}, s={s}")


def check_report_guards() -> None:
    text = " ".join(REPORT.read_text(encoding="utf-8").split())
    required = [
        "No counterexample to left primeness was found",
        "Finite exact calculations below are discovery and regression evidence only",
        "A finite coprimality scan is not a substitute",
        "s=1 all-B left prime OPEN",
        "s=2 all-B left prime OPEN",
        "Schanuel NOT CLAIMED",
    ]
    for phrase in required:
        assert phrase in text, phrase


def main() -> None:
    check_report_guards()
    check_dual_orbit_identity()

    expected_s1 = {
        1: [1, 2, 3],
        2: [2, 2, 5],
        3: [3, 3, 6],
        4: [3, 4, 8],
        5: [4, 5, 9],
        6: [5, 5, 11],
        7: [6, 6, 12],
    }
    expected_s2 = {
        1: [1, 1, 1, 1, 1, 1],
        2: [1, 1, 1, 2, 2, 2],
        3: [2, 2, 2, 2, 2, 2],
        4: [2, 2, 2, 3, 3, 3],
        5: [3, 3, 3, 3, 3, 3],
        6: [3, 3, 3, 4, 4, 4],
        7: [4, 4, 4, 4, 4, 4],
    }

    for B in range(1, 8):
        n = B + 1
        for s in (1, 2):
            assert leading_rank(B, s) == 3 * n
        got_s1 = minimal_indices(B, 1)
        got_s2 = minimal_indices(B, 2)
        assert got_s1 == expected_s1[B]
        assert got_s2 == expected_s2[B]
        assert sum(got_s1) == 3 * n
        assert sum(got_s2) == 3 * n
        assert max(got_s1) >= n
        assert max(got_s2) >= (n + 1) // 2

    print("all_B_dual_orbit_identity", True)
    print("all_B_conditional_minimal_index_sum", "3(B+1)")
    print("bounded_B_checked", list(range(1, 8)))
    print("s1_all_B_left_prime", False)
    print("s2_all_B_left_prime", False)
    print("O(A)_index_bound_possible_for_fixed_A2", False)
    print("conditional_coarse_index_scale", "Theta(B)")
    print("SCHANUEL", False)
    print("PASS")


if __name__ == "__main__":
    main()
