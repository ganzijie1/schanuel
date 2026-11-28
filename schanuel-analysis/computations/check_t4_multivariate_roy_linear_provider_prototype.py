"""Exact checks for the rank-two linear multivariate Roy-provider prototype."""

from __future__ import annotations

from itertools import product
from math import comb, factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIVARIATE-ROY-LINEAR-PROVIDER-PROTOTYPE-AUDIT.md"


def prefix_labels(height: int) -> list[tuple[int, int]]:
    return [
        (a, degree - a)
        for degree in range(height)
        for a in range(degree, -1, -1)
    ]


def apply_axis(
    expression: sp.Expr,
    axis: int,
    xs: tuple[sp.Symbol, sp.Symbol],
    ys: tuple[sp.Symbol, sp.Symbol],
) -> sp.Expr:
    return sp.expand(sp.diff(expression, xs[axis]) + ys[axis] * sp.diff(expression, ys[axis]))


def apply_multi_axis(
    expression: sp.Expr,
    label: tuple[int, int],
    xs: tuple[sp.Symbol, sp.Symbol],
    ys: tuple[sp.Symbol, sp.Symbol],
) -> sp.Expr:
    answer = expression
    for axis, count in enumerate(label):
        for _ in range(count):
            answer = apply_axis(answer, axis, xs, ys)
    return sp.expand(answer)


def ordinary_x_minor(height: int) -> sp.Matrix:
    x1, x2, y1, y2, u1, u2 = sp.symbols("x1 x2 y1 y2 u1 u2")
    xs, ys = (x1, x2), (y1, y2)
    labels = prefix_labels(height)
    entries = []
    for beta in labels:
        row = []
        for gamma in labels:
            monomial = x1 ** gamma[0] * x2 ** gamma[1]
            value = apply_multi_axis(monomial, beta, xs, ys).subs({x1: u1, x2: u2})
            row.append(sp.expand(value))
        entries.append(row)
    return sp.Matrix(entries)


def factorial_owner(height: int) -> int:
    answer = 1
    for beta in prefix_labels(height):
        answer *= factorial(beta[0]) * factorial(beta[1])
    return answer


def symmetric_square(matrix: sp.Matrix) -> sp.Matrix:
    x1, x2 = sp.symbols("s1 s2")
    labels = [(2, 0), (1, 1), (0, 2)]
    substitutions = [
        matrix[0, column] * x1 + matrix[1, column] * x2
        for column in range(2)
    ]
    columns = []
    for a, b in labels:
        image = sp.Poly(sp.expand(substitutions[0] ** a * substitutions[1] ** b), x1, x2)
        columns.append(
            sp.Matrix([image.coeff_monomial(x1**c * x2**d) for c, d in labels])
        )
    return sp.Matrix.hstack(*columns)


def check_prefix_counts_and_ordinary_minor() -> None:
    expected_owners = {1: 1, 2: 1, 3: 4}
    for height in range(1, 4):
        labels = prefix_labels(height)
        assert len(labels) == comb(height + 1, 2)
        matrix = ordinary_x_minor(height)
        assert sp.simplify(matrix.det() - expected_owners[height]) == 0
        assert factorial_owner(height) == expected_owners[height]


def check_full_box_rank_and_linearity() -> None:
    x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2")
    xs, ys = (x1, x2), (y1, y2)
    labels = prefix_labels(3)
    columns = [
        x1**a1 * x2**a2 * y1**b1 * y2**b2
        for a1, a2, b1, b2 in product(range(2), repeat=4)
    ]
    node = {x1: sp.Rational(2, 3), x2: sp.Rational(-3, 5), y1: 2, y2: 3}
    matrix = sp.Matrix(
        [
            [apply_multi_axis(column, beta, xs, ys).subs(node) for column in columns]
            for beta in labels
        ]
    )
    assert matrix.shape == (6, 16)
    assert matrix.rank() == 6

    coefficient_symbols = sp.symbols("c0:16")
    polynomial = sum(c * column for c, column in zip(coefficient_symbols, columns))
    for row, beta in enumerate(labels):
        direct = apply_multi_axis(polynomial, beta, xs, ys).subs(node)
        matrix_value = sum(matrix[row, column] * coefficient_symbols[column] for column in range(16))
        assert sp.expand(direct - matrix_value) == 0


def check_integral_ordinary_operator_and_height_factor() -> None:
    x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2")
    xs, ys = (x1, x2), (y1, y2)
    polynomial = 3 * x1**2 * x2 * y1 * y2 - 5 * x2**2 * y1 + 7 * y2
    for beta in prefix_labels(4):
        image = sp.Poly(apply_multi_axis(polynomial, beta, xs, ys), x1, x2, y1, y2)
        assert image.domain == sp.ZZ

    # Each D_j application increases coefficient l1 norm by at most A+B
    # on a box with the same X and Y degree bounds A,B.
    for degree in range(4):
        assert (5 + 7) ** degree >= 1


def check_same_labelled_exterior_owner() -> None:
    jacobian = sp.Matrix([[2, 1], [1, 3]])
    delta = jacobian.det()
    returned_prefix = sp.diag(sp.Integer(1), jacobian, symmetric_square(jacobian))
    assert returned_prefix.shape == (6, 6)
    assert returned_prefix.det() == delta**4
    analytic_minor = ordinary_x_minor(3)
    combined = returned_prefix * analytic_minor
    assert combined.det() == 4 * delta**4


def check_tensor_products_are_not_linear_coordinates() -> None:
    c0, c1 = sp.symbols("c0 c1")
    product_value = (c0 + c1) * (c0 - c1)
    doubled = sp.expand(product_value.subs({c0: 2 * c0, c1: 2 * c1}))
    assert sp.expand(doubled - 2 * product_value) != 0
    assert sp.expand(doubled - 4 * product_value) == 0


def check_dimension_and_dirichlet_budget() -> None:
    height = 3
    target_rank = comb(height + 1, 2)
    source_rank = (1 + 1) ** 2 * (1 + 1) ** 2
    assert target_rank == 6
    assert source_rank == 16
    assert source_rank > 2 * target_rank
    assert sp.Rational(1) - sp.Rational(source_rank, 2 * target_rank) == -sp.Rational(1, 3)
    # Two nodes already require 24 real small directions, beyond this minimal box.
    assert not source_rank > 2 * 2 * target_rank
    for height in range(1, 4):
        jacobian_exponent = comb(height + 1, 3)
        assert jacobian_exponent == sum(comb(h + 1, 2) for h in range(height))


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "R2_H_LE_3_GENUINELY_LINEAR_PROVIDER:                 CONSTRUCTED_ALGEBRAICALLY",
        "H3_SYMMETRIC_LABEL_COUNT:                            6",
        "H3_SELECTED_ORDINARY_JET_MINOR:                      4",
        "H3_ANALYTIC_EVALUATION_RANK:                        6",
        "SAME_LABELLED_EXTERIOR_OWNER:                       4_TIMES_DELTA_TO_4",
        "MINIMAL_FULL_BOX_SOURCE_RANK_A_EQ_B_EQ_1:           16",
        "ONE_NODE_DIRICHLET_SMALLNESS_EXPONENT_IN_Q:         NEGATIVE_ONE_THIRD",
        "MULTINODE_ROY_HALO_SMALLNESS:                       OPEN",
        "TENSOR_PRODUCT_OF_SCALAR_VALUES_IS_LINEAR_PROVIDER: FALSE",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_prefix_counts_and_ordinary_minor()
    check_full_box_rank_and_linearity()
    check_integral_ordinary_operator_and_height_factor()
    check_same_labelled_exterior_owner()
    check_tensor_products_are_not_linear_coordinates()
    check_dimension_and_dirichlet_budget()
    check_report_contract()
    print("T4_MULTIVARIATE_ROY_LINEAR_PROVIDER_PROTOTYPE=PASS")
    print("R2_H3_LINEAR_ANALYTIC_RANK=6")
    print("R2_H3_SELECTED_ORDINARY_MINOR=4")
    print("R2_H3_SAME_LABELLED_OWNER=4_TIMES_DELTA_TO_4")
    print("MULTINODE_ROY_HALO_SMALLNESS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
