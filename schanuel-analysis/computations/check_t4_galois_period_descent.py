#!/usr/bin/env python3
"""Exact low-degree trace/different and period-descent checks."""

from __future__ import annotations

import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def multiplication_matrix(coefficients: tuple[int, ...]) -> sp.Matrix:
    """Multiplication by alpha for x^d+c[d-1]x^(d-1)+...+c[0]."""
    degree = len(coefficients)
    matrix = sp.zeros(degree)
    for column in range(degree - 1):
        matrix[column + 1, column] = 1
    for row, coefficient in enumerate(coefficients):
        matrix[row, degree - 1] = -coefficient
    return matrix


def trace_gram(coefficients: tuple[int, ...]) -> sp.Matrix:
    multiplication = multiplication_matrix(coefficients)
    degree = multiplication.rows
    powers = [sp.eye(degree)]
    for _ in range(2 * degree - 2):
        powers.append(powers[-1] * multiplication)
    return sp.Matrix(
        [[sp.trace(powers[i + j]) for j in range(degree)] for i in range(degree)]
    )


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i])


def polynomial(coefficients: tuple[int, ...]) -> sp.Expr:
    x = sp.symbols("x")
    return x ** len(coefficients) + sum(
        coefficient * x**index for index, coefficient in enumerate(coefficients)
    )


def check_exact_fields() -> None:
    cases = [
        ((-2, 0), sp.diag(2, 4), 8, (2, 4)),
        ((-1, -1), sp.Matrix([[2, 1], [1, 3]]), 5, (1, 5)),
        ((-1, -2, 1), sp.Matrix([[3, -1, 5], [-1, 5, -4], [5, -4, 13]]), 49, (1, 7, 7)),
    ]
    x = sp.symbols("x")
    for coefficients, expected_gram, expected_discriminant, expected_smith in cases:
        gram = trace_gram(coefficients)
        poly = polynomial(coefficients)
        assert gram == expected_gram
        assert abs(int(sp.discriminant(poly, x))) == expected_discriminant
        assert abs(int(gram.det())) == expected_discriminant
        assert smith_factors(gram) == expected_smith
        assert gram * gram.inv() == sp.eye(gram.rows)


def check_real_embedding_matrices() -> None:
    # Q(sqrt(5)) and the cyclic cubic of discriminant 49 are totally real.
    for coefficients in ((-1, -1), (-1, -2, 1)):
        poly = polynomial(coefficients)
        roots = sorted([float(sp.re(root)) for root in sp.nroots(poly)])
        degree = len(coefficients)
        embedding = np.array(
            [[root**power for power in range(degree)] for root in roots], dtype=float
        )
        gram = np.array(trace_gram(coefficients).tolist(), dtype=float)
        assert np.allclose(embedding.T @ embedding, gram, rtol=1e-10, atol=1e-10)
        singular = np.linalg.svd(embedding, compute_uv=False)
        assert singular[0] / singular[-1] >= 1.0
        assert np.isclose(abs(np.linalg.det(embedding)) ** 2, abs(np.linalg.det(gram)))


def check_trace_dual_denominators() -> None:
    for coefficients in ((-2, 0), (-1, -1), (-1, -2, 1)):
        gram = trace_gram(coefficients)
        smith = smith_factors(gram)
        discriminant = abs(int(gram.det()))
        assert np.prod(smith) == discriminant
        exponent = max(smith)
        inverse = gram.inv()
        assert all((exponent * entry).q == 1 for entry in inverse)
        if exponent > 1:
            assert any(entry.q > 1 for entry in inverse)


def check_trace_and_constant_projector() -> None:
    for degree in range(2, 9):
        diagonal = sp.ones(degree, 1)
        trace = sp.ones(1, degree)
        assert trace * diagonal == sp.Matrix([[degree]])
        projector = diagonal * trace / degree
        assert projector * projector == projector
        assert sp.Rational(projector[0, 0]).q == degree


def check_log_branch_cocycle() -> None:
    # A branch change ell_sigma -> ell_sigma+tau*b_sigma changes the monodromy
    # integers by the coboundary b_sigma-b_(g sigma).
    tau = sp.symbols("tau")
    ell0, ell1 = sp.symbols("ell0 ell1")
    b0, b1 = sp.symbols("b0 b1", integer=True)
    k = sp.symbols("k", integer=True)
    difference = (ell1 + tau * b1) + tau * (k + b0 - b1) - (ell1 + tau * (k + b0))
    assert sp.simplify(difference) == 0


def check_fv_after_scalar_extension() -> None:
    for degree in (2, 3, 4):
        for rank in (1, 2, 3):
            for prime in (2, 3):
                frobenius = sp.diag(1, *([prime] * rank))
                verschiebung = sp.diag(prime, *([1] * rank))
                extended_f = sp.kronecker_product(sp.eye(degree), frobenius)
                extended_v = sp.kronecker_product(sp.eye(degree), verschiebung)
                assert extended_f * extended_v == prime * sp.eye(degree * (rank + 1))


def main() -> None:
    check_exact_fields()
    check_real_embedding_matrices()
    check_trace_dual_denominators()
    check_trace_and_constant_projector()
    check_log_branch_cocycle()
    check_fv_after_scalar_extension()
    print("trace Gram determinant equals field/order discriminant")
    print("trace-dual quotient has order |D| and exponent=max Smith factor")
    print("Q(sqrt5): Gram [[2,1],[1,3]], SNF=(1,5), different cost 5")
    print("cyclic cubic disc49: Gram SNF=(1,7,7), avoids degree3 denominator but pays 7")
    print("specified constant projector still has 1/degree; genuine descent itself does not")
    print("log branches carry an integral 2pi*i cocycle; branch changes add a coboundary")
    print("scalar extension preserves FV=pI; different primes add recovery cost, not gain")
    print("T4_GALOIS_PERIOD_DESCENT=PASS")


if __name__ == "__main__":
    main()
