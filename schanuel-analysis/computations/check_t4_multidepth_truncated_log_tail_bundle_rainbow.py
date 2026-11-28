#!/usr/bin/env python3
"""Exact checks for the multidepth truncated-log boundary bundle."""

from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_cross_h_boundary_cancellation import split_evaluation_matrices
from check_t4_derivative_conormal_exterior_content import quotient_polynomial
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix
from check_t4_growing_level_top_smith_rankone import origin_matrix, saturated_kernel_rows


def kernel_basis(A: int, B: int, cutoff: int) -> sp.Matrix:
    return sp.Matrix(saturated_kernel_rows(origin_matrix(A, B, cutoff))).T


def restricted_packet(A: int, B: int, T: int, nodes: list[int]):
    """Clean/boundary rows on Lambda_(T+A), in Lambda_T coordinates."""
    base = kernel_basis(A, B, T)
    next_rows = sp.Matrix(origin_matrix(A, B, T + A))[T : T + A, :]
    next_on_base = next_rows * base
    deep_coordinates = sp.Matrix.hstack(*next_on_base.nullspace())
    clean, boundary = split_evaluation_matrices(A, B, T, nodes)
    return clean * deep_coordinates, boundary * deep_coordinates, deep_coordinates


def row_indices_at_positive_depth(A: int, node_count: int):
    return [h * node_count + node for h in range(1, A + 1) for node in range(node_count)]


def maximum_distinct_depth_boundary_rank(boundary: sp.Matrix, A: int, node_count: int):
    """Brute-force the small exact packets used by this checker."""
    labels = [(h, node, h * node_count + node) for h in range(1, A + 1) for node in range(node_count)]
    maximum = 0
    witness = ()
    for size in range(1, A + 1):
        for selected in combinations(labels, size):
            depths = [item[0] for item in selected]
            if len(set(depths)) != size:
                continue
            rows = [item[2] for item in selected]
            if boundary[rows, :].rank() == size:
                maximum = size
                witness = selected
    return maximum, witness


def check_literal_injectivity_and_rainbow() -> None:
    samples = (
        (2, 3, 5, [5, 7, 11, 13]),
        (3, 3, 7, [5, 7, 11, 13]),
        (3, 4, 8, [7, 11, 13, 17, 19]),
    )
    for A, B, T, nodes in samples:
        clean, boundary, deep = restricted_packet(A, B, T, nodes)
        assert clean == sp.zeros(clean.rows, clean.cols)
        # The selected finite samples have the same injectivity asserted by
        # the uniform selected-level derivative-conormal theorem.
        assert boundary.rank() == deep.cols

        positive_rows = row_indices_at_positive_depth(A, len(nodes))
        positive_rank = boundary[positive_rows, :].rank()
        assert positive_rank >= deep.cols - B
        maximum, witness = maximum_distinct_depth_boundary_rank(
            boundary, A, len(nodes)
        )
        lower_bound = max(0, (positive_rank + B - 1) // B)
        assert maximum >= lower_bound
        assert len({item[0] for item in witness}) == maximum


def check_triangular_clean_pivots() -> None:
    # Model the literal flag shape L_(p,h)=sum_{k<h} c_(h,k)p^k b_(T+k)
    # with nonzero leading coefficients.  Distinct depths are triangular.
    labels = [(5, 1), (7, 3), (11, 4), (13, 6)]
    A = max(depth for _node, depth in labels)
    rows = []
    for node, depth in labels:
        row = [0] * A
        for k in range(depth):
            row[k] = (depth + k + 1) * node**k
        rows.append(row)
    selected_columns = [depth - 1 for _node, depth in labels]
    square = sp.Matrix(rows)[:, selected_columns]
    assert square.det() != 0


def check_literal_clean_flag_nogo() -> None:
    A, B, T = 3, 4, 8
    nodes = [7, 11, 13, 17, 19]
    clean, boundary, deep = restricted_packet(A, B, T, nodes)
    # S_bad=Lambda_(T+A): all clean rows vanish while the boundary and hence
    # the combined one-theta packet are injective.
    assert clean.rank() == 0
    assert boundary.rank() == deep.cols
    assert (clean + boundary).rank() == deep.cols

    base_dimension = kernel_basis(A, B, T).cols
    assert base_dimension - deep.cols == A


def check_partition_bound_abstractly() -> None:
    # Sharp represented-matroid examples: nu depth classes of rank B have
    # total rank nu*B, while at most one independent row may be selected per
    # depth, so the rainbow number is exactly nu.
    for depth_count, block_rank in ((2, 3), (3, 2), (4, 3)):
        dimension = depth_count * block_rank
        blocks = []
        for depth in range(depth_count):
            block = []
            for offset in range(block_rank):
                row = [0] * dimension
                row[depth * block_rank + offset] = 1
                block.append(row)
            blocks.append(block)
        all_rows = sp.Matrix([row for block in blocks for row in block])
        assert all_rows.rank() == dimension
        assert dimension // block_rank == depth_count


def fixed_depth_tail_rows(P: sp.Matrix, A: int, B: int, r: int, nu: int):
    """Rows E_r(D^h P), 0<=h<r, at T=nu-2r+1."""
    X = sp.symbols("X")
    T = nu - 2 * r + 1
    derivative = invariant_derivative_matrix(A, B)
    rows = []
    polynomials = []
    for h in range(r):
        Q_h = derivative**h * P
        assert sp.Matrix(origin_matrix(A, B, T + r)) * Q_h == sp.zeros(T + r, 1)
        quotient = quotient_polynomial(list(Q_h), A, B, T, r)
        E_h, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        assert E_h.is_zero or E_h.degree() < B
        polynomials.append(E_h)
        rows.append([E_h.coeff_monomial(X**degree) for degree in range(B)])
    return sp.Matrix(rows), polynomials


def check_exact_order_chain_candidate() -> None:
    # A literal counterexample: exact origin order does not survive the
    # truncated-log correction after division by X^T.
    A, B, r, nu = 3, 4, 2, 8
    exact_kernel = kernel_basis(A, B, nu)
    next_jet = sp.Matrix(origin_matrix(A, B, nu + 1))[nu : nu + 1, :]
    values = next_jet * exact_kernel
    column = next(index for index in range(exact_kernel.cols) if values[0, index])
    P = exact_kernel[:, column]
    assert sp.Matrix(origin_matrix(A, B, nu)) * P == sp.zeros(nu, 1)
    assert (next_jet * P)[0] != 0
    rows, polynomials = fixed_depth_tail_rows(P, A, B, r, nu)
    X = sp.symbols("X")
    assert polynomials[0] == sp.Poly(58, X)
    assert polynomials[1] == sp.Poly(24, X)
    assert rows.rank() == 1 < r

    # The obstruction is not universal degeneracy.  Fixed deterministic
    # generic combinations have full rank in these exact packets, so the
    # corrected question is a genuine nonvanishing problem.
    for A, B, r, nu in ((3, 4, 2, 8), (4, 4, 3, 10), (5, 5, 3, 12)):
        exact_kernel = kernel_basis(A, B, nu)
        coefficients = sp.ones(exact_kernel.cols, 1)
        P = exact_kernel * coefficients
        next_value = (
            sp.Matrix(origin_matrix(A, B, nu + 1))[nu : nu + 1, :] * P
        )[0]
        assert next_value != 0
        rows, _polynomials = fixed_depth_tail_rows(P, A, B, r, nu)
        assert rows.rank() == r

        # B or more distinct evaluations preserve the polynomial-row rank.
        nodes = list(range(2, B + 2))
        evaluation = sp.Matrix([[node**degree for degree in range(B)] for node in nodes])
        assert (evaluation * rows.T).rank() == r


def check_active_exponents_and_finite_depth_charge() -> None:
    t0 = Fraction(6, 5)   # A exponent
    t1 = Fraction(3, 5)   # B and requested r exponent
    u = Fraction(27, 20)  # T exponent
    codimension = Fraction(17, 10)
    ambient = t0 + t1
    assert ambient == Fraction(9, 5)
    assert ambient > codimension > u > t0 > t1

    # dim(K_A)/B has exponent A, hence beats the requested rainbow size r.
    assert ambient - t1 == t0 > t1

    main_gain = u + t1
    depth_charge = t0 + t1
    assert main_gain == Fraction(39, 20)
    assert depth_charge == Fraction(9, 5)
    assert main_gain - depth_charge == Fraction(3, 20)


def main() -> None:
    check_literal_injectivity_and_rainbow()
    check_triangular_clean_pivots()
    check_literal_clean_flag_nogo()
    check_partition_bound_abstractly()
    check_exact_order_chain_candidate()
    check_active_exponents_and_finite_depth_charge()
    print("multidepth deep-kernel boundary injectivity: PASS")
    print("distinct-depth rainbow compression: PASS")
    print("literal clean-flag no-go: PASS")
    print("exact-order fixed-depth chain universal claim: REFUTED")
    print("generic exact-order fixed-depth chain samples: FULL_RANK")
    print("active finite-factor depth charge: PASS")
    print("MULTIDEPTH_PAIRED_FRAME=CONDITIONAL")


if __name__ == "__main__":
    main()
