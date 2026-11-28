"""Order-zero Schur and homological audit for the actual T2 joint step."""

from __future__ import annotations

import sympy as sp

from check_t2_joint_newton_weighted_first_reduction import build_actual_joint_step
from check_t2_joint_nondiagonal_newton_block import canonical_gauge
from t2_six_channel_amplitude_audit import rational_order


def first_two_laurent_coefficients(value, variable):
    """Return coefficients of variable^1 and variable^0 at infinity."""
    if value == 0:
        return sp.Integer(0), sp.Integer(0)
    numerator, denominator = sp.fraction(sp.cancel(value))
    numerator_poly = sp.Poly(numerator, variable)
    denominator_poly = sp.Poly(denominator, variable)
    numerator_degree = numerator_poly.degree()
    denominator_degree = denominator_poly.degree()
    order = numerator_degree - denominator_degree
    assert order <= 1
    denominator_lead = denominator_poly.nth(denominator_degree)
    if order == 1:
        numerator_lead = numerator_poly.nth(numerator_degree)
        numerator_next = numerator_poly.nth(numerator_degree - 1)
        denominator_next = denominator_poly.nth(denominator_degree - 1)
        coefficient_one = sp.cancel(numerator_lead / denominator_lead)
        coefficient_zero = sp.cancel(
            (numerator_next * denominator_lead - numerator_lead * denominator_next)
            / denominator_lead**2
        )
        return coefficient_one, coefficient_zero
    if order == 0:
        return sp.Integer(0), sp.cancel(
            numerator_poly.nth(numerator_degree) / denominator_lead
        )
    return sp.Integer(0), sp.Integer(0)


def assert_zero_matrix(matrix):
    assert matrix.applyfunc(sp.cancel) == sp.zeros(matrix.rows, matrix.cols)


def connection(output_parameter, input_parameter):
    return (
        canonical_gauge(output_parameter).inv()
        * canonical_gauge(input_parameter)
    ).applyfunc(sp.factor)


def main():
    e, z, eta = sp.symbols("e z eta", positive=True)
    joint_step, _, _ = build_actual_joint_step(e, z)
    weights = (0, 0, 1, 2, 0, 1, 0, 0, 0, 0)

    weighted_step = sp.zeros(10)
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
            weighted_step[row, column] = weighted_value
            one, zero = first_two_laurent_coefficients(weighted_value, e)
            coefficient_one[row, column] = one
            coefficient_zero[row, column] = zero

    assert max(
        int(rational_order(value, e))
        for value in weighted_step
        if value != 0
    ) == 1

    gauge = canonical_gauge(z)
    gauge_inverse = gauge.inv()
    leading = (gauge_inverse * coefficient_one * gauge).applyfunc(sp.factor)
    order_zero = (gauge_inverse * coefficient_zero * gauge).applyfunc(sp.factor)
    expected_leading = sp.zeros(10)
    expected_leading[0, 0] = -12 * z**2
    expected_leading[3, 1] = 1
    assert leading == expected_leading

    # First Schur equation: remove order-zero coupling between the nonzero
    # one-dimensional slope block and its nine-dimensional complement.
    complement = list(range(1, 10))
    nilpotent_complement = leading.extract(complement, complement)
    slope = -12 * z**2
    resolvent = (slope * sp.eye(9) - nilpotent_complement).inv()
    correction = sp.zeros(10)
    top_coupling = order_zero.extract([0], complement)
    bottom_coupling = order_zero.extract(complement, [0])
    correction[0, 1:10] = (-top_coupling * resolvent)
    correction[1:10, 0] = (resolvent * bottom_coupling)
    schur_zero = (
        order_zero + leading * correction - correction * leading
    ).applyfunc(sp.cancel)
    assert_zero_matrix(schur_zero.extract([0], complement))
    assert_zero_matrix(schur_zero.extract(complement, [0]))

    # Second homological equation: try to separate the E_(3,1) square-zero
    # block K={1,3} from the zero-leading remainder R.  The image of ad_N
    # forces row K[0] of B_KR and column K[1] of B_RK to vanish.
    square_zero_indices = [1, 3]
    remainder_indices = [2, 4, 5, 6, 7, 8, 9]
    square_to_remainder_resonance = schur_zero.extract(
        [square_zero_indices[0]], remainder_indices
    ).applyfunc(sp.factor)
    remainder_to_square_resonance = schur_zero.extract(
        remainder_indices, [square_zero_indices[1]]
    ).applyfunc(sp.factor)

    # Slowly varying output z_out=z+eta/e contributes -eta*K*A_1 at order
    # zero, where K=P^{-1}P'.  It has only slope-column support and is removed
    # by the first Schur equation; it does not change the resonant projections.
    connection_generator = (gauge_inverse * gauge.diff(z)).applyfunc(sp.factor)
    connection_order_zero = (-eta * connection_generator * leading).applyfunc(
        sp.factor
    )
    assert all(
        connection_order_zero[row, column] == 0
        for column in range(1, 10)
        for row in range(10)
    )

    # Exact connection and four-step cocycle.  Matrix cancellation proves the
    # identity for arbitrary positive z_0,...,z_4; two symbolic parameters
    # suffice to certify the sparse formula used for uniform bounds.
    z_out = sp.symbols("z_out", positive=True)
    exact_connection = connection(z_out, z)
    expected_connection = sp.eye(10)
    expected_connection[0, 0] = z / z_out
    expected_connection[3, 0] = (
        (z - z_out) * (z + z_out) / (3 * z_out**2 * z)
    )
    expected_connection[4, 0] = -2 * (z - z_out) / z_out
    expected_connection[5, 0] = -(z - z_out) / z_out
    assert_zero_matrix(exact_connection - expected_connection)

    z0, z1, z2, z3, z4 = sp.symbols("z0 z1 z2 z3 z4", positive=True)
    four_step_connection = (
        connection(z4, z3)
        * connection(z3, z2)
        * connection(z2, z1)
        * connection(z1, z0)
    )
    assert_zero_matrix(four_step_connection - connection(z4, z0))

    resonances = {
        "square_to_remainder": {
            remainder_indices[column]: square_to_remainder_resonance[0, column]
            for column in range(len(remainder_indices))
            if square_to_remainder_resonance[0, column] != 0
        },
        "remainder_to_square": {
            remainder_indices[row]: remainder_to_square_resonance[row, 0]
            for row in range(len(remainder_indices))
            if remainder_to_square_resonance[row, 0] != 0
        },
    }

    enlarged_indices = [2, 1, 3]
    enlarged_order_zero_block = schur_zero.extract(
        enlarged_indices, enlarged_indices
    ).applyfunc(sp.factor)

    print({
        "fixed_z_leading_layer": {
            (0, 0): leading[0, 0], (3, 1): leading[3, 1]
        },
        "slope_schur_correction_nonzero_entries": {
            (row, column): sp.factor(correction[row, column])
            for row in range(10)
            for column in range(10)
            if correction[row, column] != 0
        },
        "slope_block_order_zero_scalar": sp.factor(schur_zero[0, 0]),
        "square_zero_separation_resonances": resonances,
        "minimal_enlarged_indices": enlarged_indices,
        "minimal_enlarged_order_zero_block": enlarged_order_zero_block,
        "connection_generator_nonzero_entries": {
            (row, column): connection_generator[row, column]
            for row in range(10)
            for column in range(10)
            if connection_generator[row, column] != 0
        },
        "slow_connection_order_zero_nonzero_entries": {
            (row, column): connection_order_zero[row, column]
            for row in range(10)
            for column in range(10)
            if connection_order_zero[row, column] != 0
        },
        "exact_connection_nonidentity_entries": {
            (row, column): exact_connection[row, column]
            for row in range(10)
            for column in range(10)
            if exact_connection[row, column] != (1 if row == column else 0)
        },
        "four_step_connection_cocycle": (
            "C(z4,z3) C(z3,z2) C(z2,z1) C(z1,z0) = C(z4,z0)"
        ),
        "square_zero_block_separated_at_order_zero": not any(
            resonances[side] for side in resonances
        ),
        "levinson_applied": False,
        "four_difference_accumulated_remainder_proved": False,
        "all_B_or_schanuel_claim": False,
    })


if __name__ == "__main__":
    main()
