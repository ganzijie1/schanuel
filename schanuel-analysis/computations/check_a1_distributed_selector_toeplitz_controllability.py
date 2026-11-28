"""Check the exact A=1 selector-to-Toeplitz reduction.

The all-B statements are algebraic identities proved in the companion note.
This script checks independent finite instances and does not promote them to
an all-B cyclicity theorem.
"""

from __future__ import annotations

import sympy as sp

from distributed_spectral_selector_matrix import selector_matrix


def toeplitz_matrix(B: int, q: sp.Expr) -> sp.Matrix:
    n = B + 1
    return sp.Matrix(
        n,
        n,
        lambda i, j: (
            0 if i == j else sp.cancel((i - j) / (q ** (i - j) - 1))
        ),
    )


def control_determinant(B: int, q: sp.Expr) -> sp.Expr:
    D = toeplitz_matrix(B, q)
    one = sp.ones(B + 1, 1)
    return sp.factor(sp.Matrix.hstack(*(D**k * one for k in range(B + 1))).det())


def check_block_reduction(B: int) -> None:
    U = sp.symbols("U")
    n = B + 1
    qnodes = [sp.Integer(2) ** j for j in range(n)]
    V = sp.Matrix(n, n, lambda j, m: qnodes[j] ** m)
    M = sp.diag(*range(n))
    J = sp.diag(*range(n))
    T = V * M * V.inv()
    C = J * T - T * J

    raw = selector_matrix(1, B, n, 2)
    row_order = [2 * j for j in range(n)] + [2 * j + 1 for j in range(n)]
    col_order = [2 * m for m in range(n)] + [2 * m + 1 for m in range(n)]
    H = raw.extract(row_order, col_order)
    expected = sp.Matrix.vstack(
        sp.Matrix.hstack(V, J * V),
        sp.Matrix.hstack(U * V * M, V + U * J * V * M),
    )
    assert H == expected
    assert sp.factor(H.det() - V.det() ** 2 * (sp.eye(n) + U * C).det()) == 0

    extra = selector_matrix(1, B, n + 1, 2).extract(
        row_order, [2 * n]
    )
    v = sp.Matrix([x**n for x in qnodes])
    assert extra[:n, :] == v
    assert extra[n:, :] == U * n * v

    P = sp.prod(sp.Symbol("X") - x for x in qnodes)
    X = sp.Symbol("X")
    z = (n * sp.eye(n) - T) * v
    z_formula = sp.Matrix(
        [x * sp.diff(P, X).subs(X, x) for x in qnodes]
    )
    assert sp.simplify(z - z_formula) == sp.zeros(n, 1)

    Z = sp.diag(*list(z))
    D = toeplitz_matrix(B, sp.Integer(2))
    assert sp.simplify(Z.inv() * C * Z - D) == sp.zeros(n)
    assert Z.inv() * z == sp.ones(n, 1)


def main() -> None:
    for B in range(1, 5):
        check_block_reduction(B)

    expected_q2 = {
        1: -sp.Integer(1),
        2: -sp.Rational(1, 9),
        3: sp.Rational(1, 2401),
        4: sp.Rational(1, 37515625),
        5: -sp.Rational(6561, 333160561500390625),
    }
    for B, expected in expected_q2.items():
        assert control_determinant(B, sp.Integer(2)) == expected

    q = sp.symbols("q")
    expected_symbolic = {
        1: -sp.Integer(1),
        2: -(q - 1) ** 2 / (q + 1) ** 2,
        3: (q - 1) ** 8 / (q**2 + q + 1) ** 4,
        4: (q - 1) ** 20 / ((q**2 + 1) ** 6 * (q**2 + q + 1) ** 4),
    }
    for B, expected in expected_symbolic.items():
        assert sp.cancel(control_determinant(B, q) - expected) == 0

    print(
        {
            "all_B_selector_to_PBH_reduction": True,
            "all_B_lagrange_to_toeplitz_reduction": True,
            "bounded_exact_cyclicity_checked_through_B": 5,
            "symbolic_q_formulas_checked_through_B": 4,
            "all_B_toeplitz_cyclicity": "THEOREM_IN_COMPANION_REPORT",
            "SCHANUEL_PROVED": False,
            "A1_TOEPLITZ_REDUCTION": "PASS",
        }
    )


if __name__ == "__main__":
    main()
