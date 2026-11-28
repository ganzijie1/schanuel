"""Exact non-diagonal isolation of the positive T2 Newton block.

The actual ten-dimensional operator is first transformed by the already
verified diagonal Newton gauge and then by an explicit z-rational constant
in e.  The checker isolates, but does not regularise, the surviving
one-dimensional order-one block.
"""

from __future__ import annotations

import sympy as sp

from check_t2_joint_newton_weighted_first_reduction import (
    build_actual_joint_step,
    leading_coefficient,
    sparse_leading_layer,
)
from t2_local_graph_gauge import UPPER_COL_J
from t2_six_channel_amplitude_audit import rational_order


def canonical_gauge(parameter):
    identity = sp.eye(10)
    slope_vector = sp.Matrix([
        0,
        -parameter / 4,
        -2 * parameter / 3 - 1 / (3 * parameter),
        -4 * parameter / 3,
        2,
        1,
        0,
        0,
        0,
        0,
    ])
    columns = [
        slope_vector,
        sp.Rational(3, 10) * identity[:, 0] - sp.Rational(1, 3) * identity[:, 3],
        sp.Rational(48, 5) * identity[:, 0] + identity[:, 1],
        identity[:, 2],
    ]
    columns.extend(identity[:, index] for index in range(4, 10))
    return sp.Matrix.hstack(*columns)


def matrix_from_sparse(entries):
    matrix = sp.zeros(10)
    for position, value in entries.items():
        matrix[position] = value
    return matrix


def assert_zero_matrix(matrix):
    assert matrix.applyfunc(sp.cancel) == sp.zeros(matrix.rows, matrix.cols)


def main():
    e, z, z_out = sp.symbols("e z z_out", positive=True)
    joint_step, _, _ = build_actual_joint_step(e, z)

    weights = (0, 0, 1, 2, 0, 1, 0, 0, 0, 0)
    weighted_step = sp.zeros(10)
    for row in range(10):
        for column in range(10):
            if joint_step[row, column] != 0:
                weighted_step[row, column] = sp.cancel(
                    (e - 2) ** (-weights[row])
                    * joint_step[row, column]
                    * e ** weights[column]
                )

    leading_entries = sparse_leading_layer(weighted_step, e, 1)
    leading_matrix = matrix_from_sparse(leading_entries)
    assert leading_matrix.rank() == 2
    assert sp.factor(leading_matrix.charpoly().as_expr()) == (
        sp.Symbol("lambda") ** 9 * (sp.Symbol("lambda") + 12 * z**2)
    )

    # The basis-free primary decomposition is exact.
    slope_projector = (leading_matrix**2 / (144 * z**4)).applyfunc(sp.factor)
    nilpotent_part = (
        leading_matrix + leading_matrix**2 / (12 * z**2)
    ).applyfunc(sp.factor)
    assert slope_projector.rank() == 1
    assert nilpotent_part.rank() == 1
    assert_zero_matrix(slope_projector**2 - slope_projector)
    assert_zero_matrix(nilpotent_part**2)
    assert_zero_matrix(slope_projector * nilpotent_part)
    assert_zero_matrix(nilpotent_part * slope_projector)
    assert_zero_matrix(
        leading_matrix + 12 * z**2 * slope_projector - nilpotent_part
    )
    assert_zero_matrix(
        leading_matrix**2 * (leading_matrix + 12 * z**2 * sp.eye(10))
    )

    gauge = canonical_gauge(z)
    assert sp.factor(gauge.det()) == -2 * z / 5
    canonical_leading = (gauge.inv() * leading_matrix * gauge).applyfunc(sp.factor)
    expected_canonical = sp.zeros(10)
    expected_canonical[0, 0] = -12 * z**2
    expected_canonical[3, 1] = 1
    assert canonical_leading == expected_canonical

    # This is also the leading layer of the full transformed step.  Indeed,
    # gauge and gauge^{-1} are independent of e, so multiplying the already
    # verified expansion e*A_1+O(1) cannot create an order above one, and its
    # order-one coefficient is exactly gauge^{-1}*A_1*gauge.
    weighted_orders = {
        (row, column): int(rational_order(weighted_step[row, column], e))
        for row in range(10)
        for column in range(10)
        if weighted_step[row, column] != 0
    }
    assert max(weighted_orders.values()) == 1

    # If the output gauge uses z_out while the input gauge uses z, the
    # leading layer remains lower block-triangular.  In particular its first
    # row still has only the one-dimensional slope block.
    varying_leading = (
        canonical_gauge(z_out).inv() * leading_matrix * canonical_gauge(z)
    ).applyfunc(sp.factor)
    expected_varying = sp.zeros(10)
    expected_varying[0, 0] = -12 * z**3 / z_out
    expected_varying[3, 0] = -4 * z * (z - z_out) * (z + z_out) / z_out**2
    expected_varying[3, 1] = 1
    expected_varying[4, 0] = 24 * z**2 * (z - z_out) / z_out
    expected_varying[5, 0] = 12 * z**2 * (z - z_out) / z_out
    assert varying_leading == expected_varying
    assert all(varying_leading[0, column] == 0 for column in range(1, 10))

    # The complete gauge G(e,z)=D(e)P(z) is invertible for e>=6,z>0.
    determinant_complete_gauge = sp.factor(e**sum(weights) * gauge.det())
    determinant_shifted_gauge = sp.factor(
        (e - 2) ** sum(weights) * canonical_gauge(z_out).det()
    )
    assert determinant_complete_gauge == -2 * e**4 * z / 5
    assert determinant_shifted_gauge == -2 * (e - 2) ** 4 * z_out / 5

    # Any gauge regular and invertible at e=infinity acts on the order-one
    # layer by similarity, hence cannot remove its nonzero eigenvalue.
    regular_at_infinity_elimination_possible = False

    print({
        "leading_rank": leading_matrix.rank(),
        "leading_characteristic_polynomial": sp.factor(
            leading_matrix.charpoly().as_expr()
        ),
        "minimal_polynomial": "x^2 (x+12 z^2)",
        "slope_projector_rank": slope_projector.rank(),
        "nilpotent_part_rank": nilpotent_part.rank(),
        "canonical_gauge_determinant": sp.factor(gauge.det()),
        "canonical_fixed_z_order_one_layer": {
            (0, 0): -12 * z**2,
            (3, 1): sp.Integer(1),
        },
        "weighted_actual_order_range_before_constant_gauge": (
            min(weighted_orders.values()), max(weighted_orders.values())
        ),
        "varying_z_order_one_layer": {
            (row, column): varying_leading[row, column]
            for row in range(10)
            for column in range(10)
            if varying_leading[row, column] != 0
        },
        "complete_gauge_determinant": determinant_complete_gauge,
        "shifted_complete_gauge_determinant": determinant_shifted_gauge,
        "regular_at_infinity_elimination_possible": (
            regular_at_infinity_elimination_possible
        ),
        "arbitrary_singular_rational_gauge_no_go_proved": False,
        "regular_singular_reduction_proved": False,
        "levinson_applied": False,
        "four_difference_uniformity_proved": False,
        "all_B_or_schanuel_claim": False,
        "raw_colour_determinant": (e + z) ** sum(UPPER_COL_J) / e ** sum(UPPER_COL_J),
    })


if __name__ == "__main__":
    main()
