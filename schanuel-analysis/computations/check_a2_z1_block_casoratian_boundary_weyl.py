"""Exact low-memory checks for the A=2 Z1 block-Casoratian reduction.

The determinant loop is finite evidence only.  It is not an all-B proof.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-Z1-BLOCK-CASORATIAN-BOUNDARY-WEYL.md"


def basic_matrices(j: sp.Expr, lam: sp.Expr):
    U = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    L = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 2, 0]])
    A = sp.eye(3) + lam * U + lam**2 * U**2 / 2
    C = sp.eye(3) + j * L + j**2 * L**2 / 2
    Uj = sp.simplify(C * U * C.inv())
    Bj = sp.expand(2**j) * (sp.eye(3) + lam * Uj + lam**2 * Uj**2 / 2)
    return U, L, A, C, Uj, Bj


def block_casoratian(n: int, lam: sp.Symbol) -> sp.Matrix:
    block_rows = []
    for m in range(n + 1):
        blocks = []
        for j in range(n):
            _, _, _, _, _, Bj = basic_matrices(sp.Integer(j), lam)
            blocks.append(Bj**m)
        block_rows.append(sp.Matrix.hstack(*blocks))
    return sp.Matrix.vstack(*block_rows)


def direct_orbit_matrix(n: int, lam: sp.Symbol) -> sp.Matrix:
    """Transpose of the normalized Z1 matrix, grouped by orbit point."""

    block_rows = []
    diagonal = []
    for j in range(n):
        _, _, A, C, _, _ = basic_matrices(sp.Integer(j), lam)
        diagonal.append(C)
    for m in range(n + 1):
        blocks = []
        for j in range(n):
            _, _, A, C, _, _ = basic_matrices(sp.Integer(j), lam)
            blocks.append(2 ** (j * m) * C * A**m)
        block_rows.append(sp.Matrix.hstack(*blocks))
    return sp.Matrix.vstack(*block_rows), sp.diag(*diagonal)


def chart_polynomials(B: int, lam: sp.Symbol) -> tuple[sp.Poly, sp.Poly]:
    n = B + 1
    V = block_casoratian(n, lam)
    W = V[: 3 * n, :]
    replacement_rows = list(range(3 * n - 1)) + [3 * n]
    Q = V[replacement_rows, :]
    return (
        sp.Poly(W.det(method="domain-ge"), lam, domain=sp.QQ),
        sp.Poly(Q.det(method="domain-ge"), lam, domain=sp.QQ),
    )


def check_structural_identities() -> None:
    j, lam = sp.symbols("j lambda")
    U, L, A, C, Uj, Bj = basic_matrices(j, lam)
    e3 = sp.Matrix([0, 0, 1])
    expected_u_j = sp.Matrix(
        [[-j, 1, 0], [0, -j, 1], [j**3, -3 * j**2, 2 * j]]
    )
    assert U * L - L * U == sp.eye(3) - 3 * e3 * e3.T
    assert Uj == expected_u_j
    assert Uj**3 == sp.zeros(3)
    assert sp.expand(Bj - 2**j * C * A * C.inv()) == sp.zeros(3)

    # This is the exact simultaneous change z_j=C_j x_j.
    V = block_casoratian(3, lam)
    direct, diagonal = direct_orbit_matrix(3, lam)
    assert sp.simplify(V * diagonal - direct) == sp.zeros(*direct.shape)


def check_report_guards() -> None:
    text = " ".join(REPORT.read_text(encoding="utf-8").split())
    required = [
        "does **not** prove Z1 for every `B`",
        "rank-one boundary defect",
        "s=1 all-B left primeness / Z1 OPEN",
        "right minimal indices and polynomial-right-inverse degrees are different invariants",
        "Schanuel NOT CLAIMED",
    ]
    for phrase in required:
        assert phrase in text, phrase


def main(max_B: int) -> None:
    check_report_guards()
    check_structural_identities()

    lam = sp.symbols("lambda")
    records = []
    for B in range(1, max_B + 1):
        P, Q = chart_polynomials(B, lam)
        common = sp.gcd(P, Q)
        assert common.degree() == 0
        assert P.eval(0) != 0
        records.append((B, P.degree(), Q.degree(), common.degree()))

    print("all_B_block_casoratian_equivalence", True)
    print("all_B_boundary_weyl_rank", 1)
    print("finite_two_chart_records", records)
    print("all_B_Z1_proved", False)
    print("counterexample_found", False)
    print("right_minimal_indices_equal_right_inverse_degree", False)
    print("SCHANUEL", False)
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-B", type=int, default=10)
    args = parser.parse_args()
    main(args.max_B)
