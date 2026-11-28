"""Low-memory checks for the exact A=2 minimal-state reduction.

Finite instances check algebraic identities from the companion report.  They
are deliberately not interpreted as an all-B left-primeness theorem.
"""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp

from distributed_spectral_selector_matrix import selector_matrix


U = sp.symbols("U")
ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-DISTRIBUTED-SELECTOR-MINIMAL-STATE-COMPANION.md"


def block_matrix(blocks: list[list[sp.Matrix]]) -> sp.Matrix:
    return sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in blocks))


def check_general_block_formula(A: int, B: int = 2) -> None:
    n = B + 1
    nodes = [sp.Integer(2) ** j for j in range(n)]
    V = sp.Matrix(n, n, lambda j, m: nodes[j] ** m)
    M = sp.diag(*range(n))
    J = sp.diag(*range(n))
    T = V * M * V.inv()
    raw = selector_matrix(A, B, n, A + 1)
    row_order = [(A + 1) * j + r for r in range(A + 1) for j in range(n)]
    column_order = [
        (A + 1) * m + k for k in range(A + 1) for m in range(n)
    ]
    row_scale = sp.diag(
        *(factorial(r) for r in range(A + 1) for _ in range(n))
    )
    normalized = (
        row_scale
        * raw.extract(row_order, column_order)
        * sp.diag(*(V.inv() for _ in range(A + 1)))
    )
    for r in range(A + 1):
        for k in range(A + 1):
            expected = sp.zeros(n)
            for a in range(min(r, k) + 1):
                falling = factorial(k) // factorial(k - a)
                expected += (
                    sp.binomial(r, a)
                    * falling
                    * U ** (r - a)
                    * J ** (k - a)
                    * T ** (r - a)
                )
            block = normalized[r * n : (r + 1) * n, k * n : (k + 1) * n]
            assert sp.simplify(block - expected) == sp.zeros(n)


def data(B: int):
    n = B + 1
    nodes = [sp.Integer(2) ** j for j in range(n)]
    V = sp.Matrix(n, n, lambda j, m: nodes[j] ** m)
    M = sp.diag(*range(n))
    J = sp.diag(*range(n))
    T = V * M * V.inv()
    C = J * T - T * J
    G = J**2 * T - 2 * J * T * J + T * J**2
    P = J * T**2 - 2 * T * J * T + T**2 * J
    Q = J**2 * T**2 - 2 * J * T**2 * J + T**2 * J**2 - 2 * T * G
    return n, nodes, V, J, T, C, G, P, Q


def check_base(B: int) -> tuple[sp.Matrix, tuple]:
    n, nodes, V, J, T, C, G, P, Q = data(B)
    raw = selector_matrix(2, B, n, 3)
    row_order = [3 * j + r for r in range(3) for j in range(n)]
    column_order = [3 * m + k for k in range(3) for m in range(n)]
    H = raw.extract(row_order, column_order)
    row_scale = sp.diag(*([1] * n + [1] * n + [factorial(2)] * n))
    H = row_scale * H

    expected = block_matrix(
        [
            [V, J * V, J**2 * V],
            [U * V * sp.diag(*range(n)), V + U * J * V * sp.diag(*range(n)),
             2 * J * V + U * J**2 * V * sp.diag(*range(n))],
            [U**2 * V * sp.diag(*(i * i for i in range(n))),
             2 * U * V * sp.diag(*range(n))
             + U**2 * J * V * sp.diag(*(i * i for i in range(n))),
             2 * V + 4 * U * J * V * sp.diag(*range(n))
             + U**2 * J**2 * V * sp.diag(*(i * i for i in range(n)))],
        ]
    )
    assert H == expected

    R = block_matrix(
        [
            [sp.eye(n) + U * C, U * G],
            [U**2 * P, 2 * sp.eye(n) + 4 * U * C + U**2 * Q],
        ]
    )

    normalized = H * sp.diag(V.inv(), V.inv(), V.inv())
    top = normalized[:n, :]
    middle = normalized[n : 2 * n, :] - U * T * top
    bottom = normalized[2 * n :, :] - U**2 * T**2 * top
    residual = block_matrix(
        [
            [middle[:, n : 2 * n],
             middle[:, 2 * n :] - middle[:, n : 2 * n] * (2 * J)],
            [bottom[:, n : 2 * n] - 2 * U * T * middle[:, n : 2 * n],
             bottom[:, 2 * n :] - bottom[:, n : 2 * n] * (2 * J)
             - 2 * U * T
             * (middle[:, 2 * n :] - middle[:, n : 2 * n] * (2 * J))],
        ]
    )
    assert sp.simplify(residual - R) == sp.zeros(2 * n)
    return R, (n, nodes, V, J, T, C, G, P, Q)


def extra_column(B: int, node: int, jet: int, state_data: tuple) -> sp.Matrix:
    n, nodes, V, J, T, C, G, P, Q = state_data
    raw = selector_matrix(2, B, node + 1, 3)
    row_order = [3 * j + r for r in range(3) for j in range(n)]
    column = raw.extract(row_order, [3 * node + jet])
    column = sp.diag(*([1] * n + [1] * n + [2] * n)) * column
    top = column[:n, :]
    middle = column[n : 2 * n, :] - U * T * top
    bottom = column[2 * n :, :] - U**2 * T**2 * top - 2 * U * T * middle

    v = sp.Matrix([value**node for value in nodes])
    W = node * sp.eye(n) - T
    zero = sp.zeros(n, 1)
    upper_constant = zero if jet == 0 else jet * J ** (jet - 1) * v
    lower_constant = zero if jet < 2 else jet * (jet - 1) * J ** (jet - 2) * v
    expected = sp.Matrix.vstack(
        upper_constant + U * W * J**jet * v,
        lower_constant
        + (zero if jet == 0 else 2 * jet * U * W * J ** (jet - 1) * v)
        + U**2 * W**2 * J**jet * v,
    )
    assert sp.simplify(sp.Matrix.vstack(middle, bottom) - expected) == sp.zeros(
        2 * n, 1
    )
    return expected


def is_toeplitz(matrix: sp.Matrix) -> bool:
    return all(
        sp.simplify(matrix[i, j] - matrix[i + 1, j + 1]) == 0
        for i in range(matrix.rows - 1)
        for j in range(matrix.cols - 1)
    )


def check_toeplitz_boundary(B: int, state_data: tuple) -> None:
    n, nodes, V, J, T, C, G, P, Q = state_data
    X = sp.symbols("X")
    polynomial = sp.prod(X - value for value in nodes)
    z = [
        value * sp.diff(polynomial, X).subs(X, value)
        for value in nodes
    ]
    Z = sp.diag(*z)
    D = sp.simplify(Z.inv() * C * Z)
    E = sp.simplify(Z.inv() * G * Z)
    assert is_toeplitz(D)
    assert is_toeplitz(E)
    assert not is_toeplitz(sp.simplify(Z.inv() * P * Z))
    if B >= 2:
        assert not is_toeplitz(sp.simplify(Z.inv() * Q * Z))


def companion(F: sp.Matrix) -> sp.Matrix:
    d, p = F.shape
    coefficients = []
    for degree in range(3):
        coefficients.append(F.applyfunc(lambda entry: sp.expand(entry).coeff(U, degree)))
    F0, F1, F2 = coefficients
    return block_matrix(
        [[U * sp.eye(p), -sp.eye(p)], [F0, F1 + U * F2]]
    )


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    compact_report = " ".join(report.split())
    for guard in (
        "No claim of absolute McMillan-minimality",
        "This is an all-`B` reduction, not an all-`B` controllability theorem",
        "Right-unimodularity for all `B` remains open",
        "checking coprimality of finitely many maximal minors",
        "does not prove the distributed-selector theorem or Schanuel's conjecture",
    ):
        assert " ".join(guard.split()) in compact_report, f"missing scope guard: {guard}"

    for A in range(1, 4):
        check_general_block_formula(A)

    checked = []
    for B in range(1, 4):
        R, state_data = check_base(B)
        n = B + 1
        columns = []
        for node in (n, n + 1):
            for jet in range(3):
                columns.append(extra_column(B, node, jet, state_data))
        check_toeplitz_boundary(B, state_data)

        # Check both L=B+2 and L=B+3 companion patterns at several fibers.
        for extra_nodes in (1, 2):
            Gamma = sp.Matrix.hstack(*columns[: 3 * extra_nodes])
            F = sp.Matrix.hstack(R, Gamma)
            L = companion(F)
            d, p = F.shape
            assert L.shape == (p + d, 2 * p)
            for value in (sp.Integer(0), sp.Integer(1), sp.Integer(-1)):
                assert (F.subs(U, value).rank() == d) == (
                    L.subs(U, value).rank() == p + d
                )
        checked.append(B)

    print(
        {
            "all_B_schur_reduction_formula": "proved_in_report",
            "all_B_companion_rank_equivalence": "proved_in_report",
            "general_A_block_formula_checked": [1, 2, 3],
            "finite_identity_checks_B": checked,
            "L_cases_checked": ["B+2", "B+3"],
            "direct_A1_toeplitz_extension": False,
            "all_B_left_primeness_proved": False,
            "SCHANUEL_PROVED": False,
            "A2_MINIMAL_STATE_COMPANION": "PASS",
        }
    )


if __name__ == "__main__":
    main()
