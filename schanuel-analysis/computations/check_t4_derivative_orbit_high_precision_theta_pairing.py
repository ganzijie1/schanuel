#!/usr/bin/env python3
"""Exact checks for derivative-orbit high-precision theta pairing."""

from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_growing_level_top_smith_rankone import origin_matrix, saturated_kernel_rows
from check_t4_stable_return_smith_spectrum import log_powers


def origin_kernel_basis(A: int, B: int, cutoff: int) -> sp.Matrix:
    return sp.Matrix(saturated_kernel_rows(origin_matrix(A, B, cutoff))).T


def exact_order_vector(A: int, B: int, nu: int) -> sp.Matrix:
    kernel = origin_kernel_basis(A, B, nu)
    next_row = sp.Matrix(origin_matrix(A, B, nu + 1))[nu, :]
    for column in range(kernel.cols):
        vector = kernel[:, column]
        if (next_row * vector)[0] != 0:
            return vector
    raise AssertionError("origin flag did not drop at the requested order")


def precision_quotient(
    vector: sp.Matrix, A: int, B: int, T: int, derivative: int, precision: int
) -> sp.Poly:
    X = sp.symbols("X")
    differentiated = invariant_derivative_matrix(A, B) ** derivative * vector
    powers = log_powers(A, precision)
    total = 0
    for i in range(A + 1):
        u_i = sum(
            sp.Rational(value.numerator, value.denominator) * X**degree
            for degree, value in enumerate(powers[i])
        )
        q_i = sum(
            differentiated[j * (A + 1) + i] * (1 + X) ** j
            for j in range(B + 1)
        )
        total += u_i * q_i
    total = sp.Poly(sp.expand(total), X)
    quotient, remainder = sp.div(total, sp.Poly(X ** (T - derivative), X))
    assert remainder.is_zero
    return quotient


def x_order(poly: sp.Poly) -> int:
    return min(monomial[0] for monomial, coefficient in poly.terms() if coefficient)


def coefficient_matrix(polynomials: list[sp.Poly]) -> sp.Matrix:
    X = polynomials[0].gens[0]
    degree = max(poly.degree() for poly in polynomials)
    return sp.Matrix(
        [[poly.coeff_monomial(X**k) for poly in polynomials] for k in range(degree + 1)]
    )


def packet_check(A: int, B: int, r: int, nu: int) -> tuple[int, int]:
    assert r <= B and 2 * r <= nu + 1
    X = sp.symbols("X")
    T = nu - 2 * r + 1
    precision = nu + 1
    seed = exact_order_vector(A, B, nu)
    D = invariant_derivative_matrix(A, B)
    orbit = [D**h * seed for h in range(2 * r)]

    jet_rows = sp.Matrix(origin_matrix(A, B, T + r))[T : T + r, :]
    orbit_matrix = sp.Matrix.hstack(*orbit)
    clean = jet_rows * orbit_matrix
    assert clean.rank() == r
    assert jet_rows * sp.Matrix.hstack(*orbit[:r]) == sp.zeros(r, r)
    assert clean[:, r:].rank() == r

    old_tails = []
    high_tails = []
    for h in range(r):
        for target, level in ((old_tails, T), (high_tails, precision)):
            quotient = precision_quotient(orbit[h], A, B, T, r, level)
            tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
            assert remainder.is_zero
            target.append(tail)

    old_rank = coefficient_matrix(old_tails).rank()
    high_matrix = coefficient_matrix(high_tails)
    assert high_matrix.rank() == r
    assert [x_order(poly) for poly in high_tails] == list(reversed(range(r)))
    assert all(poly.degree() <= B + 2 * r - 1 for poly in high_tails)

    nodes = list(range(2, 2 + B + 2 * r))
    boundary = sp.Matrix([[poly.eval(node) for poly in high_tails] for node in nodes])
    assert boundary.rank() == r
    row_pivots = list(boundary.T.rref()[1])[:r]
    selected_nodes = [nodes[index] for index in row_pivots]
    clean_labels = sp.Matrix(
        [[node**degree for degree in range(r)] for node in selected_nodes]
    )
    assert clean_labels.det() != 0
    assert boundary[row_pivots, :].det() != 0
    assert sp.diag(clean_labels, boundary[row_pivots, :]).rank() == 2 * r
    return old_rank, high_matrix.rank()


def main() -> None:
    samples = ((3, 4, 3, 10), (4, 5, 4, 14), (2, 4, 2, 8))
    ranks = [packet_check(*sample) for sample in samples]
    assert all(high == sample[2] for (_, high), sample in zip(ranks, samples))
    assert any(old < sample[2] for (old, _), sample in zip(ranks, samples))
    print(f"old/high precision boundary ranks: {ranks}")
    print("derivative-orbit clean anti-triangular block: PASS")
    print("high-precision distinct tail orders and same-label pairing: PASS")
    print("T4_DERIVATIVE_ORBIT_HIGH_PRECISION_THETA_PAIRING=PASS")


if __name__ == "__main__":
    main()
