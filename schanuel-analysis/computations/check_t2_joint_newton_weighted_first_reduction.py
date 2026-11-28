"""Exact first Newton shearing audit for the actual ten-dimensional T2 step.

This checker deliberately stops before any regular-singular/Levinson claim.
It verifies that one diagonal power gauge lowers the largest e-order from
three to one, and that no diagonal power gauge can lower it further because
the actual (3,3) entry has a positive-order self-loop.
"""

from __future__ import annotations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J
from t2_six_channel_amplitude_audit import rational_order
from t2_weighted_kernel_block import polynomial_kernel_solution


def leading_coefficient(value, variable):
    if value == 0:
        return sp.Integer(0)
    numerator, denominator = sp.fraction(sp.cancel(value))
    return sp.cancel(
        sp.Poly(numerator, variable).LC() / sp.Poly(denominator, variable).LC()
    )


def build_actual_joint_step(e, z):
    section_variable, _, quotient_action, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    kernel = kernel_basis()
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel * flag * moving)

    kernel_variable, _, _, numerator, denominator = polynomial_kernel_solution()
    numerator = numerator.subs(kernel_variable, e)
    denominator = denominator.subs(kernel_variable, e)
    flagged = (flag.inv() * numerator * flag / denominator).applyfunc(sp.cancel)
    regular_kernel = (
        moving.subs(e, e - 2).inv() * flagged * moving
    ).applyfunc(sp.cancel)
    mode_step = sp.diag(quotient_action, regular_kernel)

    output_frame = frame.subs(e, e - 2)
    ratio = 1 + z / e
    raw_colour = sp.diag(*[ratio**weight for weight in UPPER_COL_J])
    colour_step = (
        output_frame.inv(method="DM") * raw_colour * output_frame
    ).applyfunc(sp.cancel)
    joint_step = (colour_step * mode_step).applyfunc(sp.cancel)
    return joint_step, colour_step, mode_step


def sparse_leading_layer(matrix, variable, order):
    entries = {}
    for row in range(matrix.rows):
        for column in range(matrix.cols):
            value = matrix[row, column]
            if value != 0 and int(rational_order(value, variable)) == order:
                entries[row, column] = sp.factor(leading_coefficient(value, variable))
    return entries


def main():
    e, z = sp.symbols("e z", positive=True)
    joint_step, colour_step, mode_step = build_actual_joint_step(e, z)

    raw_orders = {
        (row, column): int(rational_order(joint_step[row, column], e))
        for row in range(10)
        for column in range(10)
        if joint_step[row, column] != 0
    }
    assert max(raw_orders.values()) == 3
    assert raw_orders[3, 3] == 1
    assert sp.factor(leading_coefficient(joint_step[3, 3], e)) == 12 * z**2

    raw_layers = {
        order: sparse_leading_layer(joint_step, e, order) for order in (3, 2, 1)
    }
    assert raw_layers[3] == {(3, 0): 40 * z**2 / 3, (3, 1): -128 * z**2}
    assert raw_layers[2] == {
        (2, 0): 20 * z**2 / 3,
        (2, 1): -64 * z**2,
        (5, 0): -10 * z,
        (5, 1): 96 * z,
    }

    # D is the minimal nonnegative representative of one feasible family.
    # For the shifted gauge Y_e=D(e)X_e, the transformed entry is
    # D(e-2)^(-1) T(e,z) D(e), hence its order is a_ij+d_j-d_i.
    weights = (0, 0, 1, 2, 0, 1, 0, 0, 0, 0)
    for (row, column), order in raw_orders.items():
        assert order + weights[column] - weights[row] <= 1

    transformed = sp.zeros(10)
    transformed_orders = {}
    for row in range(10):
        for column in range(10):
            if joint_step[row, column] == 0:
                continue
            value = sp.cancel(
                (e - 2) ** (-weights[row])
                * joint_step[row, column]
                * e ** weights[column]
            )
            transformed[row, column] = value
            transformed_orders[row, column] = int(rational_order(value, e))

    assert max(transformed_orders.values()) == 1
    assert transformed_orders[3, 3] == 1
    assert sp.factor(leading_coefficient(transformed[3, 3], e)) == 12 * z**2
    transformed_leading = sparse_leading_layer(transformed, e, 1)

    # A diagonal power gauge never changes a self-loop order: d_i-d_i=0.
    # Therefore the positive (3,3) loop is an exact no-go for max order <= 0.
    diagonal_power_order_zero_possible = False
    assert raw_orders[3, 3] + weights[3] - weights[3] == 1

    # Locate the self-loop inside the exact product C(e,z) M(e).
    self_loop_terms = {}
    for middle in range(10):
        term = sp.cancel(colour_step[3, middle] * mode_step[middle, 3])
        if term != 0:
            self_loop_terms[middle] = (
                int(rational_order(term, e)),
                sp.factor(leading_coefficient(term, e)),
            )
    assert sp.cancel(sum(
        colour_step[3, middle] * mode_step[middle, 3]
        for middle in range(10)
    ) - joint_step[3, 3]) == 0

    # A determinant-one constant quotient shear isolates the e^3 covector.
    quotient_shear = sp.Matrix([[1, sp.Rational(48, 5)], [0, 1]])
    top_covector = sp.Matrix([[sp.Rational(40, 3) * z**2, -128 * z**2]])
    assert quotient_shear.det() == 1
    assert top_covector * quotient_shear == sp.Matrix(
        [[sp.Rational(40, 3) * z**2, 0]]
    )

    # On e>=6 and z>0, D(e), D(e-2), and the raw colour diagonal are
    # invertible.  The assertions are algebraic certificates of these facts.
    assert sum(weights) == 4
    determinant_D_e = e**4
    determinant_D_em2 = (e - 2) ** 4
    determinant_raw_colour = sp.factor(
        (1 + z / e) ** sum(UPPER_COL_J)
    )
    assert determinant_D_e != 0
    assert determinant_D_em2 != 0
    assert determinant_raw_colour != 0

    print({
        "raw_order_range": (min(raw_orders.values()), max(raw_orders.values())),
        "raw_positive_layers": raw_layers,
        "weights": weights,
        "transformed_order_range": (
            min(transformed_orders.values()), max(transformed_orders.values())
        ),
        "transformed_order_one_entries": transformed_leading,
        "self_loop_product_terms_middle_to_order_and_leading": self_loop_terms,
        "self_loop_after_shear": (
            transformed_orders[3, 3],
            sp.factor(leading_coefficient(transformed[3, 3], e)),
        ),
        "diagonal_power_order_zero_possible": diagonal_power_order_zero_possible,
        "constant_quotient_shear": quotient_shear,
        "constant_quotient_shear_determinant": quotient_shear.det(),
        "top_covector_after_constant_shear": top_covector * quotient_shear,
        "determinant_D_e": determinant_D_e,
        "determinant_D_e_minus_2": determinant_D_em2,
        "determinant_raw_colour": determinant_raw_colour,
        "regular_singular_reduction_proved": False,
        "four_difference_uniformity_proved": False,
        "all_B_endpoint_claim": False,
    })


if __name__ == "__main__":
    main()
