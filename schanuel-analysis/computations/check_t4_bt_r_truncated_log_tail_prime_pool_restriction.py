#!/usr/bin/env python3
"""Exact checks for the fixed-depth `(BT_r)` restriction audit."""

from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_conormal_exterior_content import quotient_polynomial
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    saturated_kernel_rows,
)
from check_t4_stable_return_smith_spectrum import log_powers


def origin_kernel_basis(A: int, B: int, cutoff: int) -> sp.Matrix:
    """Ambient-coefficient columns forming a saturated origin-kernel basis."""
    return sp.Matrix(saturated_kernel_rows(origin_matrix(A, B, cutoff))).T


def tail_matrix_on_deeper_kernel(A: int, B: int, T: int, r: int):
    """Return E_r: Lambda_(T+r) -> Poly_<B and its ambient basis."""
    deeper = origin_kernel_basis(A, B, T + r)
    X = sp.symbols("X")
    columns = []
    for column in range(deeper.cols):
        quotient = quotient_polynomial(list(deeper[:, column]), A, B, T, r)
        tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        assert tail.is_zero or tail.degree() < B
        columns.append([tail.coeff_monomial(X**k) for k in range(B)])
    matrix = sp.Matrix(columns).T if columns else sp.zeros(B, 0)
    return matrix, deeper


def literal_numerator(vector: sp.Matrix, A: int, B: int, T: int, r: int):
    """The numerator in formula (1.5)."""
    X = sp.symbols("X")
    differentiated = invariant_derivative_matrix(A, B) ** r * vector
    powers = log_powers(A, T)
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
    return sp.Poly(sp.expand(total), X)


def check_literal_formula_and_ambient_ranks() -> None:
    X = sp.symbols("X")
    samples = ((2, 2, 4, 2), (2, 3, 6, 2), (3, 4, 8, 3), (4, 4, 9, 4))
    for A, B, T, r in samples:
        tail, deeper = tail_matrix_on_deeper_kernel(A, B, T, r)
        assert tail.rank() == B
        for column in range(min(3, deeper.cols)):
            vector = deeper[:, column]
            numerator = literal_numerator(vector, A, B, T, r)
            quotient = quotient_polynomial(list(vector), A, B, T, r)
            E, remainder = sp.div(quotient, sp.Poly(X**r, X))
            assert remainder.is_zero
            assert numerator == sp.Poly(sp.expand(X**T * E.as_expr()), X)


def evaluation_matrix(nodes: list[int], B: int, r: int, scaled: bool) -> sp.Matrix:
    rows = []
    for node in nodes:
        factor = node**r if scaled else 1
        rows.append([factor * node**degree for degree in range(B)])
    return sp.Matrix(rows)


def check_prime_pool_rank_and_same_labels() -> None:
    A, B, T, r = 3, 4, 8, 3
    tail, _deeper = tail_matrix_on_deeper_kernel(A, B, T, r)
    nodes = [11, 13, 17, 19, 23, 29]
    unscaled = evaluation_matrix(nodes, B, r, False) * tail
    scaled = evaluation_matrix(nodes, B, r, True) * tail
    assert unscaled.rank() == tail.rank() == B
    assert scaled.rank() == tail.rank()

    # Choose boundary row pivots; the same distinct nodes give an invertible
    # clean Vandermonde block of size r.
    row_pivots = list(scaled.T.rref()[1])[:r]
    selected_nodes = [nodes[index] for index in row_pivots]
    clean = sp.Matrix([[node**degree for degree in range(r)] for node in selected_nodes])
    assert clean.det() != 0

    # Select source columns for a square boundary minor and check that the
    # literal p^r factors remain rowwise in the same-label determinant.
    selected_unscaled = unscaled[row_pivots, :]
    source_pivots = list(selected_unscaled.rref()[1])[:r]
    det_unscaled = selected_unscaled[:, source_pivots].det()
    det_scaled = scaled[row_pivots, source_pivots].det()
    assert det_unscaled != 0
    assert det_scaled == sp.prod(node**r for node in selected_nodes) * det_unscaled

    # Short-interval label-prime unit condition for the clean Vandermonde.
    vandermonde = sp.prod(
        selected_nodes[j] - selected_nodes[i]
        for i in range(r)
        for j in range(i + 1, r)
    )
    assert all(vandermonde % node for node in selected_nodes)


def literal_sharp_restriction_witness():
    """Construct S_bad inside the literal (3,4,8,3) origin packet."""
    A, B, T, r = 3, 4, 8, 3
    ambient_kernel = origin_kernel_basis(A, B, T)
    next_rows = sp.Matrix(origin_matrix(A, B, T + r))[T : T + r, :]
    next_on_V = next_rows * ambient_kernel
    assert next_on_V.rank() == r

    # F=Lambda_(T+r) expressed in coordinates of V=Lambda_T.
    F = sp.Matrix.hstack(*next_on_V.nullspace())
    X = sp.symbols("X")
    tail_columns = []
    for column in range(F.cols):
        polynomial = ambient_kernel * F[:, column]
        quotient = quotient_polynomial(list(polynomial), A, B, T, r)
        tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        tail_columns.append([tail.coeff_monomial(X**k) for k in range(B)])
    E = sp.Matrix(tail_columns).T
    assert E.rank() == B

    # U is a coordinate complement on which the next-jet map is invertible.
    pivot_columns = list(next_on_V.rref()[1])[:r]
    U = sp.eye(ambient_kernel.cols)[:, pivot_columns]
    ker_E = sp.Matrix.hstack(*E.nullspace())
    S_bad = U.row_join(F * ker_E)
    assert S_bad.rank() == ambient_kernel.cols - B
    assert (next_on_V * S_bad).rank() == r

    # Compute S_bad intersect F as the kernel of next jets on S_bad and
    # verify that its tail image is zero.
    intersection_coefficients = sp.Matrix.hstack(*(next_on_V * S_bad).nullspace())
    intersection = S_bad * intersection_coefficients
    assert intersection.rank() == ker_E.cols
    assert F.row_join(intersection).rank() == F.rank()
    for column in range(intersection.cols):
        f_coordinates = F.gauss_jordan_solve(intersection[:, column])[0]
        assert E * f_coordinates == sp.zeros(B, 1)

    return ambient_kernel.cols, S_bad.rank(), intersection.rank()


def check_scalable_unit_coordinate_obstruction() -> None:
    for r, B, bulk in ((2, 3, 7), (3, 4, 20), (5, 7, 31)):
        dimension = r + B + bulk
        # Coordinates are U | Y | Z.  F=Y+Z, E projects to Y, and
        # S_bad=U+Z.  Every displayed basis vector is a unit vector.
        J = sp.zeros(r, dimension)
        J[:, :r] = sp.eye(r)
        E = sp.zeros(B, B + bulk)
        E[:, :B] = sp.eye(B)
        S_bad = sp.eye(dimension)[:, list(range(r)) + list(range(r + B, dimension))]
        F = sp.eye(dimension)[:, list(range(r, dimension))]
        K = sp.eye(dimension)[:, list(range(r + B, dimension))]
        assert J.rank() == r and E.rank() == B
        assert dimension - S_bad.rank() == B
        assert (J * S_bad).rank() == r
        assert S_bad.row_join(K).rank() == S_bad.rank()
        assert E * F.T * K == sp.zeros(B, bulk)


def main() -> None:
    check_literal_formula_and_ambient_ranks()
    check_prime_pool_rank_and_same_labels()
    literal_dimensions = literal_sharp_restriction_witness()
    check_scalable_unit_coordinate_obstruction()
    print("BT_r literal formula and ambient tail ranks: PASS")
    print("overcomplete prime-pool exact rank and same-label factors: PASS")
    print(f"literal sharp restriction dimensions V,S,K={literal_dimensions}")
    print("scalable unit-coordinate obstruction: PASS")
    print("BT_R_ON_ACTUAL_DEEPER_SHORT_KERNEL=OPEN")


if __name__ == "__main__":
    main()
