"""Exact minimal enlarged resonant state and four-step transfer for T2."""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from check_t2_joint_newton_weighted_first_reduction import build_actual_joint_step
from check_t2_joint_nondiagonal_newton_block import canonical_gauge
from check_t2_joint_order_zero_homological_obstruction import (
    assert_zero_matrix,
    first_two_laurent_coefficients,
)


def exterior_square(matrix):
    pairs = list(combinations(range(matrix.rows), 2))
    result = sp.zeros(len(pairs))
    for target_index, target in enumerate(pairs):
        for source_index, source in enumerate(pairs):
            result[target_index, source_index] = sp.factor(
                matrix.extract(target, source).det()
            )
    return result


def enlarged_step(level, parameter):
    involution = sp.Matrix([
        [sp.Rational(1, 5), -sp.Rational(3, 20)],
        [-sp.Rational(32, 5), -sp.Rational(1, 5)],
    ])
    first_forcing = 8 * (2 * parameter**2 + 1) ** 2 / (15 * parameter**2)
    second_forcing = (
        56 * parameter**4
        + 15 * parameter**3
        + 166 * parameter**2
        - 6
    ) / (15 * parameter**2)
    return sp.Matrix([
        [involution[0, 0], involution[0, 1], 0],
        [involution[1, 0], involution[1, 1], 0],
        [first_forcing, level + second_forcing, -10],
    ])


def main():
    e, z = sp.symbols("e z", positive=True)
    joint_step, _, _ = build_actual_joint_step(e, z)
    weights = (0, 0, 1, 2, 0, 1, 0, 0, 0, 0)

    coefficient_one = sp.zeros(10)
    coefficient_zero = sp.zeros(10)
    for row in range(10):
        for column in range(10):
            value = joint_step[row, column]
            if value == 0:
                continue
            weighted_value = sp.cancel(
                (e - 2) ** (-weights[row]) * value * e ** weights[column]
            )
            one, zero = first_two_laurent_coefficients(weighted_value, e)
            coefficient_one[row, column] = one
            coefficient_zero[row, column] = zero

    gauge = canonical_gauge(z)
    leading = (gauge.inv() * coefficient_one * gauge).applyfunc(sp.factor)
    order_zero = (gauge.inv() * coefficient_zero * gauge).applyfunc(sp.factor)

    complement = list(range(1, 10))
    nilpotent_complement = leading.extract(complement, complement)
    slope = -12 * z**2
    resolvent = (slope * sp.eye(9) - nilpotent_complement).inv()
    correction = sp.zeros(10)
    correction[0, 1:10] = -order_zero.extract([0], complement) * resolvent
    correction[1:10, 0] = resolvent * order_zero.extract(complement, [0])
    schur_zero = (
        order_zero + leading * correction - correction * leading
    ).applyfunc(sp.cancel)

    enlarged_indices = [2, 1, 3]
    actual_enlarged_leading = leading.extract(enlarged_indices, enlarged_indices)
    actual_enlarged_zero = schur_zero.extract(
        enlarged_indices, enlarged_indices
    ).applyfunc(sp.factor)
    expected_enlarged_step = enlarged_step(e, z)
    assert_zero_matrix(
        expected_enlarged_step
        - e * actual_enlarged_leading
        - actual_enlarged_zero
    )

    involution = expected_enlarged_step[:2, :2]
    assert involution**2 == sp.eye(2)
    assert sp.factor(involution.charpoly().as_expr()) == (
        sp.Symbol("lambda") - 1
    ) * (sp.Symbol("lambda") + 1)

    # Fixed-z exact polynomial shear of the truncated enlarged dynamics.
    forcing = expected_enlarged_step[2, :2]
    forcing_one = sp.Matrix([[0, 1]])
    forcing_zero = (forcing - e * forcing_one).applyfunc(sp.factor)
    inverse_gap = (10 * sp.eye(2) + involution).inv()
    q_one = (forcing_one * inverse_gap).applyfunc(sp.factor)
    q_zero = ((forcing_zero + 2 * q_one * involution) * inverse_gap).applyfunc(
        sp.factor
    )
    q = (e * q_one + q_zero).applyfunc(sp.factor)
    assert q_one == sp.Matrix([[sp.Rational(32, 495), sp.Rational(17, 165)]])
    assert sp.factor((10 * sp.eye(2) + involution).det()) == 99

    polynomial_gauge = sp.eye(3)
    polynomial_gauge[2, 0:2] = q
    shifted_polynomial_gauge = polynomial_gauge.subs(e, e - 2)
    fixed_normal = (
        shifted_polynomial_gauge.inv()
        * expected_enlarged_step
        * polynomial_gauge
    ).applyfunc(sp.factor)
    assert fixed_normal == sp.diag(involution, sp.Integer(-10))

    # Four actual truncated dynamics steps, allowing a different positive z
    # at each step.  This is not a pure connection product.
    z0, z1, z2, z3 = sp.symbols("z0 z1 z2 z3", positive=True)
    parameters = (z0, z1, z2, z3)
    four_step = sp.eye(3)
    for index, parameter in enumerate(parameters):
        four_step = enlarged_step(e - 2 * index, parameter) * four_step

    assert four_step[:2, :2] == sp.eye(2)
    assert four_step[:2, 2] == sp.zeros(2, 1)
    assert four_step[2, 2] == 10000

    def forcing_row(index, parameter):
        return enlarged_step(e - 2 * index, parameter)[2, :2]

    expected_bottom = (
        forcing_row(3, z3) * involution
        - 10 * forcing_row(2, z2)
        + 100 * forcing_row(1, z1) * involution
        - 1000 * forcing_row(0, z0)
    )
    assert_zero_matrix(four_step[2, :2] - expected_bottom)
    assert expected_bottom.diff(e) == sp.Matrix([[
        sp.Rational(-3232, 5), sp.Rational(-5151, 5)
    ]])

    # Fixed-z closed form and the polynomial-gauge endpoint identity.
    fixed_four_step = four_step.subs({z0: z, z1: z, z2: z, z3: z}).applyfunc(
        sp.factor
    )
    endpoint_identity = (
        polynomial_gauge.subs(e, e - 8)
        * sp.diag(sp.eye(2), sp.Integer(10000))
        * polynomial_gauge.inv()
    ).applyfunc(sp.factor)
    assert fixed_four_step == endpoint_identity

    expected_fixed_bottom = sp.Matrix([[
        -8
        * (1212 * e * z**2 + 8484 * z**4 + 1212 * z**3 + 14900 * z**2 + 505)
        / (15 * z**2),
        -(
            5151 * e * z**2
            + 19392 * z**4
            + 5151 * z**3
            + 56760 * z**2
            - 2020
        )
        / (5 * z**2),
    ]])
    assert_zero_matrix(fixed_four_step[2, :2] - expected_fixed_bottom)

    exterior_two = exterior_square(fixed_four_step)
    expected_exterior_two = sp.Matrix([
        [1, 0, 0],
        [fixed_four_step[2, 1], 10000, 0],
        [-fixed_four_step[2, 0], 0, 10000],
    ])
    assert_zero_matrix(exterior_two - expected_exterior_two)
    assert sp.factor(fixed_four_step.det()) == 10000

    vector_e_leading = {
        (2, 0): sp.Rational(-3232, 5),
        (2, 1): sp.Rational(-5151, 5),
    }
    exterior_e_leading = {
        (1, 0): sp.Rational(-5151, 5),
        (2, 0): sp.Rational(3232, 5),
    }
    for position, value in vector_e_leading.items():
        assert sp.Poly(fixed_four_step[position], e).LC() == value
    for position, value in exterior_e_leading.items():
        assert sp.Poly(exterior_two[position], e).LC() == value

    print({
        "enlarged_indices": enlarged_indices,
        "actual_enlarged_leading": actual_enlarged_leading,
        "actual_enlarged_order_zero": actual_enlarged_zero,
        "involution_eigenvalues": (1, -1),
        "gap_determinant": 99,
        "polynomial_shear_q_one": q_one,
        "polynomial_shear_q_zero": q_zero,
        "fixed_z_normal_form": fixed_normal,
        "variable_z_four_step_bottom_row": expected_bottom.applyfunc(sp.factor),
        "fixed_z_four_step": fixed_four_step,
        "fixed_z_exterior_square_four_step": exterior_two,
        "fixed_z_exterior_cube_four_step": sp.factor(fixed_four_step.det()),
        "vector_degree_in_e": 1,
        "exterior_square_degree_in_e": 1,
        "exterior_cube_degree_in_e": 0,
        "additional_growth_class": "polynomial degree at most one",
        "logarithmic_growth_from_enlarged_block": False,
        "factorial_growth_from_enlarged_block": False,
        "levinson_applied": False,
        "full_ten_dimensional_remainder_closed": False,
        "all_B_or_schanuel_claim": False,
    })


if __name__ == "__main__":
    main()
