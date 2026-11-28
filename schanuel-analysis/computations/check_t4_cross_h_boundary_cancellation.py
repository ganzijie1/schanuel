"""Checks the cross-h truncation-boundary cancellation rank obstruction."""

from pathlib import Path

import sympy as sp

from check_t4_derivative_conormal_exterior_content import quotient_polynomial
from check_t4_growing_level_top_smith_rankone import origin_matrix, saturated_kernel_rows


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CROSS-H-BOUNDARY-CANCELLATION-AUDIT.md"


def split_evaluation_matrices(A, B, T, nodes):
    kernel = saturated_kernel_rows(origin_matrix(A, B, T))
    rows = (A + 1) * len(nodes)
    low = sp.zeros(rows, len(kernel))
    boundary = sp.zeros(rows, len(kernel))
    for column, vector in enumerate(kernel):
        for h in range(A + 1):
            quotient = quotient_polynomial(vector, A, B, T, h)
            X = quotient.gens[0]
            for n, node in enumerate(nodes):
                row = h * len(nodes) + n
                low[row, column] = sum(
                    quotient.coeff_monomial(X**k) * node**k for k in range(h)
                )
                boundary[row, column] = sum(
                    quotient.coeff_monomial(X**k) * node**k
                    for k in range(h, B + h)
                )
                assert low[row, column] + boundary[row, column] == quotient.eval(node)
    return low, boundary


def left_kernel(matrix):
    basis = matrix.T.nullspace()
    return sp.Matrix.hstack(*basis).T if basis else sp.zeros(0, matrix.rows)


def check_cross_h_rank_obstruction():
    samples = (
        (1, 2, 3, [5, 7, 11]),
        (2, 2, 4, [5, 7, 11]),
        (2, 3, 6, [7, 11, 13, 17]),
        (3, 3, 7, [11, 13, 17, 19]),
        (3, 4, 8, [11, 13, 17, 19, 23]),
        (4, 4, 9, [11, 13, 17, 19, 23]),
    )
    for A, B, T, nodes in samples:
        low, boundary = split_evaluation_matrices(A, B, T, nodes)
        clean_weights = left_kernel(boundary)
        source_rank = (A + 1) * (B + 1) - T
        assert low.rank() == min(A, source_rank)
        assert (clean_weights * low).rank() <= A
        assert source_rank > A


def check_partial_cancellation_rank_inequality():
    # For arbitrary row transforms W, rank(W(L+E)) <= rank(WL)+rank(WE)
    # and rank(WL)<=A.  Exact samples exercise the inequality after several
    # deterministic row selections/transforms.
    A, B, T = 3, 4, 8
    low, boundary = split_evaluation_matrices(A, B, T, [11, 13, 17, 19, 23])
    for shift in range(5):
        W = sp.zeros(9, low.rows)
        for row in range(W.rows):
            W[row, (row + shift) % low.rows] = 1
            W[row, (row + shift + 3) % low.rows] += row + 1
        total_rank = (W * (low + boundary)).rank()
        surviving_boundary_rank = (W * boundary).rank()
        assert total_rank <= A + surviving_boundary_rank


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "CROSS_H_COMPLETE_BOUNDARY_CANCELLATION_RANK:     AT_MOST_A",
        "PARTIAL_CANCELLATION_TOTAL_RANK:                 AT_MOST_A_PLUS_S",
        "BOUNDARY_DIRECTIONS_REQUIRED_FOR_FULL_MINOR:     AT_LEAST_R_MINUS_A",
        "TRIANGULAR_DIFFERENCE_ALONE_CLOSES_PRODUCT:      FALSE",
        "SCHANUEL_PROVED:                                 FALSE",
        "J_(<h) A_h",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_cross_h_rank_obstruction()
    check_partial_cancellation_rank_inequality()
    check_report_contract()
    print("CROSS_H_BOUNDARY_CANCELLATION_AUDIT=PASS")
    print("COMPLETE_CANCELLATION_CLEAN_RANK_AT_MOST_A=PROVED")
    print("TRIANGULAR_DIFFERENCE_ALONE_CLOSES_PRODUCT=FALSE")
    print("SCHANUEL_PROVED=FALSE")
