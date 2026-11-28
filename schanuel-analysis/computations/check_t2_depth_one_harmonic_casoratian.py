"""Exact minimal depth-one harmonic model for the T2 Casoratian frontier.

The rank theorem is conditional on the displayed normal form.  The checker
does not assert that the actual growing fundamental product has that form.
"""

from __future__ import annotations

import re
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-DEPTH-ONE-HARMONIC-CASORATIAN-NORMAL-FORM.md"
Q = (-2, -1, -1, -1, -1, -1, -1, -3)
X, EPSILON = sp.symbols("X EPSILON")

# A deterministic exact witness.  Pair (a,b) represents a+b X, where X is
# the formal depth-one harmonic/log variable.
P = (
    ((2, 5), (7, 1)), ((4, 7), (6, 4)),
    ((1, 4), (4, 4)), ((7, 1), (3, 6)),
    ((5, 1), (1, 1)), ((1, 4), (4, 6)),
    ((2, 7), (5, 2)), ((6, 2), (3, 1)),
)
Q1 = (
    ((7, 7), (3, 1)), ((4, 4), (7, 2)),
    ((1, 7), (5, 7)), ((6, 4), (7, 2)),
    ((3, 1), (6, 5)), ((6, 2), (1, 5)),
    ((4, 4), (3, 2)), ((7, 4), (4, 7)),
)


def difference_leading(coefficient: tuple[int, int], power: int,
                       order: int) -> sp.Expr:
    """Formal leading operator for Delta_2^order on B^power P(log B)."""
    value = sp.Integer(coefficient[0]) + coefficient[1] * X
    for shift in range(order):
        value = sp.diff(value, X) + (power - shift) * value
    return sp.expand(2**order * value).subs(X, 2)


def witness_matrices() -> tuple[sp.Matrix, sp.Matrix]:
    leading = sp.zeros(8)
    correction = sp.zeros(8)
    for column in range(8):
        for graph_row in range(2):
            power = Q[column] + 2 * graph_row
            for order in range(1, 5):
                row = 2 * (order - 1) + graph_row
                leading[row, column] = difference_leading(
                    P[column][graph_row], power, order
                )
                correction[row, column] = difference_leading(
                    Q1[column][graph_row], power - 1, order
                )
    return leading, correction


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)
    for anchor in (
        "DEPTH-ONE MODEL FORCES P23=P24=0; ACTUAL NORMAL FORM OPEN",
        "rank M_23 <= 4+1+1=6",
        "rank[M_23 M_24] <= 7",
        "99421782016",
    ):
        assert anchor in flat

    # Six middle graph columns have equal powers in each graph row.  At the
    # leading depth-one harmonic layer, each is in the span of four universal
    # vectors: row 0/1 crossed with coefficient 1/X.  The two edge columns
    # can each add at most one dimension.
    generic = sp.symbols("a0:16")
    universal = []
    for graph_row in range(2):
        power = -1 + 2 * graph_row
        for harmonic_degree in range(2):
            coefficient = (1, 0) if harmonic_degree == 0 else (0, 1)
            vector = sp.zeros(8, 1)
            for order in range(1, 5):
                vector[2 * (order - 1) + graph_row, 0] = difference_leading(
                    coefficient, power, order
                )
            universal.append(vector)
    universal_span = sp.Matrix.hstack(*universal)
    assert universal_span.rank() == 4

    leading, correction = witness_matrices()
    assert leading.rank() == 6
    assert leading.det() == 0

    polynomial = sp.Poly(
        (leading + EPSILON * correction).det(method="domain-ge"), EPSILON
    )
    assert polynomial.coeff_monomial(EPSILON**0) == 0
    assert polynomial.coeff_monomial(EPSILON**1) == 0
    assert polynomial.coeff_monomial(EPSILON**2) == 99421782016

    # A leading depth-two harmonic coefficient has three basis functions per
    # graph row.  Six middle columns may then span all six of those directions;
    # the two edge columns can complete rank eight.  This is the exact boundary
    # of the depth-one rank proof.
    depth_two_vectors = []
    for graph_row in range(2):
        power = -1 + 2 * graph_row
        for degree in range(3):
            vector = sp.zeros(8, 1)
            coefficient = sp.Poly(X**degree, X)
            pair = None
            value = coefficient.as_expr()
            for order in range(1, 5):
                operated = value
                for shift in range(order):
                    operated = sp.diff(operated, X) + (power - shift) * operated
                vector[2 * (order - 1) + graph_row, 0] = (
                    2**order * operated
                ).subs(X, 2)
            depth_two_vectors.append(vector)
    assert sp.Matrix.hstack(*depth_two_vectors).rank() == 6

    print({
        "middle_depth_one_universal_span_dimension": 4,
        "leading_full_rank_upper_bound": 6,
        "first_correction_full_rank_upper_bound": 7,
        "exact_witness_leading_rank": leading.rank(),
        "exact_witness_epsilon_coefficients": {
            0: polynomial.coeff_monomial(EPSILON**0),
            1: polynomial.coeff_monomial(EPSILON**1),
            2: polynomial.coeff_monomial(EPSILON**2),
        },
        "depth_two_middle_span_dimension": 6,
        "actual_depth_one_normal_form_proved": False,
        "actual_P25_nonzero_proved": False,
        "T2_DEPTH_ONE_HARMONIC_CASORATIAN": "PASS",
    })


if __name__ == "__main__":
    main()
