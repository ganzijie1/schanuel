"""Low-memory checks for the growing-B spectral-Hermite contact family."""

from __future__ import annotations

from functools import reduce
from math import comb, factorial
from pathlib import Path

import sympy as sp

from tropical_plucker_scan import prolongation_matrix_from_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "GROWING-B-SPECTRAL-HERMITE-CONTACT-PENCIL.md"
T, Z, W = sp.symbols("T Z W")


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def local_jet(poly: sp.Expr, degree: int, node: sp.Expr) -> list[sp.Expr]:
    values = []
    current = poly
    for _ in range(degree + 1):
        values.append(sp.expand(current.subs({Z: node, W: 1})))
        current = derivation(current)
    return values


def coalescent_matrix(A: int, B: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                factorial(a) * comb(k, a - s) * j ** (k - a + s)
                if a >= s and k >= a - s
                else 0
                for j in range(B + 1)
                for a in range(A + 1)
            ]
            for s in range(B + 1)
            for k in range(A + 1)
        ]
    )


def predicted_coalescent_abs_det(A: int, B: int) -> sp.Rational:
    factorial_part = sp.prod(factorial(a) for a in range(A + 1)) ** (B + 1)
    vandermonde = sp.prod(j - i for i in range(B + 1) for j in range(i + 1, B + 1))
    correction = sp.prod(
        sp.Rational(comb(A - i, B - 2 * i), comb(B - i, B - 2 * i))
        ** (B - 2 * i)
        for i in range((B - 1) // 2 + 1)
    )
    return sp.expand(factorial_part * vandermonde ** (A + 1) * correction)


def check_coalescent_formula() -> None:
    for A in range(1, 7):
        for B in range(1, min(A, 4) + 1):
            actual = abs(coalescent_matrix(A, B).det(method="domain-ge"))
            assert actual == predicted_coalescent_abs_det(A, B), (A, B)
    # The first forbidden square case exposes the B>A boundary.
    assert coalescent_matrix(1, 2).det() == 0


def construct_example() -> tuple[sp.Expr, sp.Matrix, sp.Matrix, sp.Matrix]:
    A, B = 3, 2
    nodes = (1, 2, 3)
    contacts = (2, 3, 4)
    basis = [Z**a * W**j for j in range(B + 1) for a in range(A + 1)]
    G = W * Z**A

    rows: list[list[sp.Expr]] = []
    rhs: list[sp.Expr] = []
    for node, contact in zip(nodes, contacts):
        basis_values = [local_jet(monomial, A, node) for monomial in basis]
        g_values = local_jet(G, A, node)
        for order in range(A + 1):
            rows.append([values[order] for values in basis_values])
            rhs.append(contact * g_values[order])

    interpolation = sp.Matrix(rows)
    assert interpolation.det() == 248832
    coefficients = interpolation.inv() * sp.Matrix(rhs)
    F = sp.expand(sum(value * monomial for value, monomial in zip(coefficients, basis)))
    pencil = sp.expand(F - T * G)

    jets = []
    current = pencil
    for _ in range(A + 1):
        jets.append(sp.Poly(sp.expand(current.subs(W, 1)), Z))
        current = derivation(current)
    coefficient_matrix = sp.Matrix(
        [[jet.coeff_monomial(Z**row) for jet in jets] for row in range(A + 1)]
    )
    full = prolongation_matrix_from_rows(coefficient_matrix)
    return pencil, coefficient_matrix, full[1:, :], full


def minor(matrix: sp.Matrix, columns: tuple[int, ...]) -> sp.Poly:
    return sp.Poly(sp.expand(matrix[:, columns].det()), T)


def check_exact_example() -> None:
    pencil, coefficient_matrix, nonconstant, full = construct_example()
    assert sp.Poly(pencil, Z, W, T).degree(Z) == 3
    assert sp.Poly(pencil, Z, W, T).degree(W) == 2
    assert sp.Poly(pencil, Z, W, T).degree(T) == 1

    expected_contacts = sp.Poly((T - 2) * (T - 3) * (T - 4), T).monic()
    expected_determinant = 4 * (T - 2) * (T - 3) * (T - 4) * (27 * T - 263)
    assert sp.expand(coefficient_matrix.det() - expected_determinant) == 0

    for node, contact in zip((1, 2, 3), (2, 3, 4)):
        specialized = coefficient_matrix.subs(T, contact)
        evaluation = sp.Matrix([[node**row for row in range(4)]])
        assert evaluation * specialized == sp.zeros(1, 4)
        assert specialized.rank() == 3
        assert full.subs(T, contact).rank() == 4
        assert nonconstant.subs(T, contact).rank() == 4

    # Two minors on each side are enough: their gcds are the asserted contents.
    plus_minors = [
        minor(nonconstant, (0, 1, 2, 4)),
        minor(nonconstant, (0, 1, 3, 5)),
    ]
    full_minors = [
        minor(full, (0, 1, 2, 3, 4)),
        minor(full, (0, 1, 2, 3, 5)),
        minor(full, (0, 1, 2, 4, 5)),
    ]
    assert reduce(sp.gcd, plus_minors).degree() == 0
    assert reduce(sp.gcd, full_minors).monic() == expected_contacts
    assert max(value.degree() for value in plus_minors) == 4
    assert max(value.degree() for value in full_minors) == 5

    # Every full maximal minor contains the prescribed factors.  This avoids
    # enumerating them while still checking the divisibility half of the proof.
    for contact in (2, 3, 4):
        assert full.subs(T, contact).rank() < full.rows


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "GROWING_B_FIXED_NODE_SAME_SOURCE_FAMILY:          PROVED",
        "FIXED_NODE_CAN_BE_INTEGRAL_W_EQ_1:                PROVED",
        "ALL_K_CONSECUTIVE_D_JETS:                         PROVED",
        "NUMBER_OF_PRESCRIBED_CONTACT_FIBERS:              B+1",
        "NONCONSTANT_PROLONGATION_GCD:                     ONE",
        "PRIMITIVE_ADJACENT_DEGREE_DEFECT:                 AT_LEAST_B",
        "ANISOTROPIC_AB_OVER_K_TENDS_TO_INFINITY:          PROVED",
        "ACTIVE_K_MUCH_GREATER_THAN_A_WINDOW:              OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    check_coalescent_formula()
    check_exact_example()
    check_report_contract()
    print("GROWING_B_SPECTRAL_HERMITE_CONTACT_CHECK=PASS")


if __name__ == "__main__":
    main()
