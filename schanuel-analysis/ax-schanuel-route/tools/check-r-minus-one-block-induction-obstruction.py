"""Finite audits for Note 1734; no economic-window Hermite theorem."""

from __future__ import annotations

import math
import sympy as sp


def check_resource_ledger() -> None:
    # Disjoint local bases require s(2r-1)=2T+s columns, exactly s-1 more
    # than the global row count.  This is feasible in an interior window but
    # fails in the final thin strip near half density.
    witnessed_multiple_blocks = False
    witnessed_boundary_failure = False
    witnessed_interior_feasibility = False
    for r in range(3, 15):
        for s in range(1, r + 1):
            T = s * (r - 1)
            if 2 * T + 1 <= r * r:
                disjoint_need = s * (2 * r - 1)
                global_rows = 2 * T + 1
                assert disjoint_need - global_rows == s - 1
                if s > 1:
                    witnessed_multiple_blocks = True
                    if disjoint_need > r * r:
                        witnessed_boundary_failure = True
                    else:
                        witnessed_interior_feasibility = True
                    assert s * r * r > r * r
    assert witnessed_multiple_blocks
    assert witnessed_boundary_failure
    assert witnessed_interior_feasibility


def check_local_rank_does_not_stack() -> None:
    matrix = sp.Matrix([[1, 1], [1, 1]])
    assert matrix[0, :].rank() == 1
    assert matrix[1, :].rank() == 1
    assert matrix[0, 0] != 0 and matrix[1, 1] != 0
    assert matrix.rank() == 1 and matrix.det() == 0


def check_compound_dimension_collapse() -> None:
    for D0 in range(2, 8):
        for blocks in range(2, 6):
            tensor_dimension = (D0 + 1) ** blocks
            total_degree_dimension = blocks * D0 + 1
            assert tensor_dimension > total_degree_dimension


def check_diagonal_specialization_cancellation() -> None:
    theta1, theta2, theta = sp.symbols("theta1 theta2 theta")
    block_matrix = sp.Matrix([[1, theta1], [1, theta2]])
    determinant = sp.expand(block_matrix.det())
    assert determinant == theta2 - theta1
    assert determinant != 0
    assert sp.expand(determinant.subs({theta1: theta, theta2: theta})) == 0


def check_layer_sum_collisions() -> None:
    z = sp.symbols("z")
    # Products of local degree windows collapse exponent vectors to their
    # total.  Every interior coefficient has multiple compositions.
    for D0 in range(2, 7):
        for blocks in range(2, 5):
            generating = sp.Poly(sum(z**d for d in range(D0 + 1)) ** blocks, z)
            coefficients = list(reversed(generating.all_coeffs()))
            assert max(coefficients) > 1
            assert sum(coefficients) == (D0 + 1) ** blocks
            assert len(coefficients) == blocks * D0 + 1


def check_filtered_block_induction() -> None:
    # Exact symbolic instance of Proposition 6.1: a block-lower-triangular
    # matrix has determinant equal to the product of diagonal determinants.
    a, b, c, d, p, q, r, s = sp.symbols("a b c d p q r s")
    A = sp.Matrix([[a, b], [c, d]])
    D = sp.Matrix([[p, q], [r, s]])
    lower = sp.Matrix([[2, 3], [5, 7]])
    zero = sp.zeros(2, 2)
    whole = A.row_join(zero).col_join(lower.row_join(D))
    assert sp.expand(whole.det() - A.det() * D.det()) == 0

    # Removing filtration separation permits cancellation even with nonzero
    # scalar diagonal blocks.
    bad = sp.Matrix([[1, 1], [1, 1]])
    assert bad[0, 0] * bad[1, 1] != 0 and bad.det() == 0


def check_degree_scale() -> None:
    for r in range(3, 20):
        D0 = (r - 1) ** 2
        for s in range(1, 5):
            T = s * (r - 1)
            assert s * D0 == T * (r - 1)


if __name__ == "__main__":
    check_resource_ledger()
    check_local_rank_does_not_stack()
    check_compound_dimension_collapse()
    check_diagonal_specialization_cancellation()
    check_layer_sum_collisions()
    check_filtered_block_induction()
    check_degree_scale()
    print("PASS: r-1 block-induction obstructions and sufficient criterion checked")
    print("SCOPE: finite linear algebra only; no economic-window rank theorem")
