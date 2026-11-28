"""Low-memory checks for rectangular spectral-Hermite contact pencils."""

from __future__ import annotations

from functools import reduce
from math import comb, factorial
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RECTANGULAR-SPECTRAL-HERMITE-CONTACT-PENCIL.md"
T, Z, W = sp.symbols("T Z W")


def exact_rank(matrix: sp.Matrix) -> int:
    return DomainMatrix.from_Matrix(matrix).rank()


def spectral_entry(a: int, j: int, k: int, row: int) -> int:
    drop = a - row
    if drop < 0 or drop > k:
        return 0
    return comb(k, drop) * j ** (k - drop) * factorial(a) // factorial(row)


def confluent_matrix(A: int, B: int, K: int, nodes: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                spectral_entry(a, j, k, order)
                for j in range(B + 1)
                for a in range(A + 1)
            ]
            for order in range(nodes)
            for k in range(K)
        ]
    )


def check_rectangular_rank_lemma() -> None:
    for A in range(1, 6):
        for B in range(1, A + 1):
            dimension = (A + 1) * (B + 1)
            candidates = {A + 1, min(A + 2, dimension - 1), dimension // 2, dimension - 1}
            for K in sorted(value for value in candidates if A + 1 <= value < dimension):
                nodes = dimension // K
                matrix = confluent_matrix(A, B, K, nodes)
                assert exact_rank(matrix) == nodes * K, (A, B, K, nodes)


def local_jet_matrix(A: int, B: int, orders: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [spectral_entry(a, j, k, 0) for j in range(B + 1) for a in range(A + 1)]
            for k in range(orders)
        ]
    )


def coefficient_matrix(vector: sp.Matrix, A: int, B: int, K: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                sum(
                    vector[j * (A + 1) + a] * spectral_entry(a, j, k, row)
                    for j in range(B + 1)
                    for a in range(A + 1)
                )
                for k in range(K)
            ]
            for row in range(A + 1)
        ]
    )


def check_local_contact_lemma() -> None:
    for A in range(1, 5):
        for B in range(1, A + 1):
            dimension = (A + 1) * (B + 1)
            maximal = local_jet_matrix(A, B, dimension - 1)
            kernel = maximal.nullspace()
            assert len(kernel) == 1
            for K in range(A + 1, dimension):
                coefficients = coefficient_matrix(kernel[0], A, B, K)
                assert coefficients[0, :].is_zero_matrix
                assert exact_rank(coefficients) == A, (A, B, K)


def deleted_constraint_matrix(A: int, B: int, K: int, y: list[int]) -> sp.Matrix:
    rows = []
    for k in range(K):
        rows.append(
            [
                sum(y[row - 1] * spectral_entry(a, j, k, row) for row in range(1, A + 1))
                for j in range(B + 1)
                for a in range(A + 1)
            ]
        )
        rows.append(
            [
                sum(y[row] * spectral_entry(a, j, k, row) for row in range(A + 1))
                for j in range(B + 1)
                for a in range(A + 1)
            ]
        )
    return sp.Matrix(rows)


def check_deleted_strata_formula() -> None:
    for A in range(1, 5):
        for B in range(1, A + 1):
            dimension = (A + 1) * (B + 1)
            for K in range(A + 1, min(dimension, A + 4)):
                for length in range(1, A + 2):
                    y = [0] * (A + 1 - length) + list(range(1, length + 1))
                    expected = min((B + 1) * length, 2 * K, dimension)
                    assert exact_rank(deleted_constraint_matrix(A, B, K, y)) == expected


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def prolongation(coefficient_rows: sp.Matrix) -> sp.Matrix:
    degree = coefficient_rows.rows - 1
    columns = []
    for column in range(coefficient_rows.cols):
        values = list(coefficient_rows[:, column])
        columns.extend((values + [0], [0] + values))
    return sp.Matrix(degree + 2, len(columns), lambda row, col: columns[col][row])


def example_matrices() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix]:
    F = sp.expand(
        -2 * W**2 * Z**3
        - 2 * W**2 * Z**2
        - sp.Rational(8560, 19) * W**2 * Z
        + sp.Rational(28643, 19) * W**2
        + sp.Rational(4544, 19) * W * Z**3
        - sp.Rational(18212, 19) * W * Z**2
        + sp.Rational(9134, 19) * W * Z
        - sp.Rational(23148, 19) * W
        + sp.Rational(2860, 19) * Z**3
        + sp.Rational(1384, 19) * Z**2
        - sp.Rational(1120, 19) * Z
        + sp.Rational(4589, 19)
    )
    pencil = sp.expand(F - T * W * Z**3)
    jets = []
    current = pencil
    for _ in range(5):
        jets.append(sp.Poly(current.subs(W, 1), Z))
        current = derivation(current)
    coefficients = sp.Matrix(
        [[jet.coeff_monomial(Z**row) for jet in jets] for row in range(4)]
    )
    full = prolongation(coefficients)
    return coefficients, full[1:, :], full


def minor(matrix: sp.Matrix, columns: tuple[int, ...]) -> sp.Poly:
    return sp.Poly(sp.expand(matrix[:, columns].det()), T)


def check_exact_example() -> None:
    coefficients, nonconstant, full = example_matrices()
    for node, contact in ((1, 2), (2, 3)):
        specialized = coefficients.subs(T, contact)
        evaluation = sp.Matrix([[node**row for row in range(4)]])
        assert evaluation * specialized == sp.zeros(1, 5)
        assert specialized.rank() == 3
        assert nonconstant.subs(T, contact).rank() == 4
        assert full.subs(T, contact).rank() == 4

    plus_minors = [
        minor(nonconstant, (0, 1, 2, 3)),
        minor(nonconstant, (0, 1, 2, 4)),
    ]
    full_minors = [
        minor(full, (0, 1, 2, 3, 4)),
        minor(full, (0, 1, 2, 3, 5)),
        minor(full, (0, 1, 2, 4, 6)),
    ]
    expected = sp.Poly((T - 2) * (T - 3), T).monic()
    assert reduce(sp.gcd, plus_minors).degree() == 0
    assert reduce(sp.gcd, full_minors).monic() == expected
    assert max(value.degree() for value in plus_minors) == 4
    assert max(value.degree() for value in full_minors) == 5


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "RECTANGULAR_SPECTRAL_HERMITE_INTERPOLATION:       PROVED",
        "FIXED_INTEGRAL_NODE_W_EQ_1:                       PROVED",
        "K_CONSECUTIVE_GENUINE_D_JETS:                     PROVED",
        "DELETED_PROLONGATION_GCD:                         ONE",
        "PRIMITIVE_ADJACENT_DEFECT:                        AT_LEAST_R_MINUS_ONE",
        "ACTIVE_EXPONENT_WINDOW_LOWER_BOUND:               PROVED",
    ):
        assert marker in text, marker


def main() -> None:
    check_rectangular_rank_lemma()
    check_local_contact_lemma()
    check_deleted_strata_formula()
    check_exact_example()
    check_report_contract()
    print("RECTANGULAR_SPECTRAL_HERMITE_CONTACT_CHECK=PASS")


if __name__ == "__main__":
    main()
