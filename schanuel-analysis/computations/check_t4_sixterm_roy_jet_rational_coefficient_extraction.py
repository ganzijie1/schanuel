#!/usr/bin/env python3
"""Checks for the Roy-jet rational coefficient extraction audit."""

from math import factorial

import sympy as sp


def falling(k: int, r: int) -> int:
    if k < r:
        return 0
    return factorial(k) // factorial(k - r)


def jet_matrix(A: int, B: int, K: int, include_three: bool = True) -> sp.Matrix:
    columns = [(r, j) for j in range(B + 1) for r in range(A + 1)]
    rows = []
    for k in range(K + 1):
        row = []
        for r, j in columns:
            if k < r:
                value = 0
            else:
                value = falling(k, r) * j ** (k - r)
            if include_three:
                value *= 3**j
            row.append(value)
        rows.append(row)
    return sp.Matrix(rows)


def check_rank_and_kernel() -> None:
    for A in range(3):
        for B in range(3):
            M = (A + 1) * (B + 1)
            for K in range(M + 2):
                matrix = jet_matrix(A, B, K)
                expected_rank = min(K + 1, M)
                assert matrix.rank() == expected_rank
                assert len(matrix.nullspace()) == M - expected_rank


def check_confluent_determinant() -> None:
    for A, B in [(1, 1), (1, 2), (2, 1), (2, 2)]:
        M = (A + 1) * (B + 1)
        determinant = abs(int(jet_matrix(A, B, M - 1).det()))
        predicted = 3 ** ((A + 1) * B * (B + 1) // 2)
        predicted *= sp.prod(factorial(r) for r in range(A + 1)) ** (B + 1)
        predicted *= sp.prod(
            (ell - j) ** ((A + 1) ** 2)
            for j in range(B + 1)
            for ell in range(j + 1, B + 1)
        )
        assert determinant == predicted


def check_hermite_selector() -> None:
    X = sp.symbols("X")
    A, B, j0 = 2, 3, 1
    raw = (X - j0) ** A * sp.prod(
        (X - j) ** (A + 1) for j in range(B + 1) if j != j0
    )
    assert sp.degree(raw, X) == (A + 1) * (B + 1) - 1

    normalization = 3**j0 * factorial(A) * sp.prod(
        (j0 - j) ** (A + 1) for j in range(B + 1) if j != j0
    )
    selector = sp.cancel(raw / normalization)

    for j in range(B + 1):
        for r in range(A + 1):
            value = sp.diff(selector, X, r).subs(X, j)
            expected = sp.Rational(1, 3**j0) if (r, j) == (A, j0) else 0
            assert sp.simplify(value - expected) == 0

    denominator = 3**j0 * factorial(A) * (
        factorial(j0) * factorial(B - j0)
    ) ** (A + 1)
    assert abs(normalization) == denominator


def check_first_rational_aggregate() -> None:
    X = sp.symbols("X")
    A, B = 3, 4
    aggregate = sp.expand(sp.prod((X - j) ** A for j in range(B + 1)))
    assert sp.degree(aggregate, X) == A * (B + 1)
    for j in range(B + 1):
        for r in range(A):
            assert sp.diff(aggregate, X, r).subs(X, j) == 0
    assert sp.Poly(aggregate, X).coeff_monomial(X**A) == ((-1) ** B * factorial(B)) ** A


def check_sharp_adaptive_obstruction() -> None:
    # Choose P in the one-dimensional kernel of the first M-1 jets at
    # (Z,W)=(0,3).  Then Q_k(V)=(D^kP)(V,3) all vanish at V=0 for
    # k<=M-2, so their span cannot contain the constant polynomial 1.
    A, B = 2, 2
    M = (A + 1) * (B + 1)
    truncated = jet_matrix(A, B, M - 2)
    kernel = truncated.nullspace()
    assert len(kernel) == 1
    coefficient_vector = kernel[0]
    assert coefficient_vector != sp.zeros(M, 1)
    assert jet_matrix(A, B, M - 1).rank() == M

    V = sp.symbols("V")
    columns = [(r, j) for j in range(B + 1) for r in range(A + 1)]
    P = sum(
        coefficient_vector[index] * V**r * sp.Symbol("W") ** j
        for index, (r, j) in enumerate(columns)
    )
    W = sp.Symbol("W")

    def D(poly: sp.Expr) -> sp.Expr:
        return sp.diff(poly, V) + W * sp.diff(poly, W)

    iterate = P
    for k in range(M - 1):
        Qk = sp.expand(iterate.subs(W, 3))
        assert Qk.subs(V, 0) == 0
        iterate = sp.expand(D(iterate))


def check_exponents() -> None:
    t0 = sp.Rational(6, 5)
    t1 = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    extraction = t0 + t1
    assert extraction == sp.Rational(9, 5)
    assert extraction > t0
    assert extraction > u
    assert t1 < extraction


def main() -> None:
    check_rank_and_kernel()
    check_confluent_determinant()
    check_hermite_selector()
    check_first_rational_aggregate()
    check_sharp_adaptive_obstruction()
    check_exponents()
    print("PASS: Roy-jet rational coefficient extraction identities verified")


if __name__ == "__main__":
    main()
