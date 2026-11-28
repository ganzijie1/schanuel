"""Exact negative-layer closure audit for the enlarged T2 resonant state.

The computation is deliberately coefficientwise.  It never expands a dense
exterior-power matrix and keeps only the Laurent layers needed by the audit.
"""

from __future__ import annotations

import sympy as sp

from check_t2_joint_newton_weighted_first_reduction import build_actual_joint_step
from check_t2_joint_nondiagonal_newton_block import canonical_gauge
from check_t2_joint_order_zero_homological_obstruction import (
    first_two_laurent_coefficients,
)
from check_t2_minimal_enlarged_resonant_transfer import enlarged_step


def rational_laurent_coefficient(value, variable, power):
    """Coefficient of variable**power at infinity, using polynomial division."""
    if value == 0:
        return sp.Integer(0)
    numerator, denominator = map(sp.Poly, sp.cancel(value).as_numer_denom(),
                                 (variable, variable))
    shift = numerator.degree() - denominator.degree()
    if power > shift:
        return sp.Integer(0)
    # Reverse coefficients and divide the two power series at t=1/variable.
    ncoeff = numerator.all_coeffs()
    dcoeff = denominator.all_coeffs()
    quotient = []
    for degree in range(shift - power + 1):
        rhs = ncoeff[degree] if degree < len(ncoeff) else sp.Integer(0)
        for index in range(1, min(degree, len(dcoeff) - 1) + 1):
            rhs -= dcoeff[index] * quotient[degree - index]
        quotient.append(sp.cancel(rhs / dcoeff[0]))
    return quotient[-1]


def coefficient_matrix(matrix, variable, power):
    return sp.Matrix(matrix.rows, matrix.cols, lambda r, c:
                     rational_laurent_coefficient(matrix[r, c], variable, power))


def coefficient_matrices(matrix, variable, low, high):
    result = {power: sp.zeros(matrix.rows, matrix.cols)
              for power in range(low, high + 1)}
    for row in range(matrix.rows):
        for column in range(matrix.cols):
            value = matrix[row, column]
            if value == 0:
                continue
            numerator_expr, denominator_expr = sp.cancel(value).as_numer_denom()
            numerator = sp.Poly(numerator_expr, variable)
            denominator = sp.Poly(denominator_expr, variable)
            shift = numerator.degree() - denominator.degree()
            ncoeff = numerator.all_coeffs()
            dcoeff = denominator.all_coeffs()
            quotient = []
            for degree in range(max(0, shift - low) + 1):
                rhs = ncoeff[degree] if degree < len(ncoeff) else sp.Integer(0)
                for index in range(1, min(degree, len(dcoeff) - 1) + 1):
                    rhs -= dcoeff[index] * quotient[degree - index]
                quotient.append(sp.cancel(rhs / dcoeff[0]))
            for power in range(low, high + 1):
                degree = shift - power
                if 0 <= degree < len(quotient):
                    result[power][row, column] = quotient[degree]
    return result


def series_multiply(left, right, low, high):
    size = next(iter(left.values())).rows
    result = {}
    for power in range(low, high + 1):
        value = sp.zeros(size)
        for left_power, left_value in left.items():
            right_power = power - left_power
            if right_power in right:
                value += left_value * right[right_power]
        result[power] = value.applyfunc(sp.cancel)
    return result


def inverse_unit_series(series, low):
    """Invert I+sum_{j>=1} A_j t^j, returned with e powers -j."""
    identity = series[0]
    result = {0: identity}
    for degree in range(1, -low + 1):
        value = sp.zeros(identity.rows)
        for index in range(1, degree + 1):
            value += series.get(-index, sp.zeros(identity.rows)) * result[-degree + index]
        result[-degree] = (-value).applyfunc(sp.cancel)
    return result


def main():
    e = sp.symbols("e", positive=True)
    # A rational probe first locates the sparse support.  The final checker
    # below will parameterise only the channels that survive this probe.
    z = sp.Rational(2)
    joint_step, _, _ = build_actual_joint_step(e, z)
    print("stage: built", flush=True)
    weights = (0, 0, 1, 2, 0, 1, 0, 0, 0, 0)
    weighted = sp.zeros(10)
    for row in range(10):
        for column in range(10):
            if joint_step[row, column] != 0:
                weighted[row, column] = sp.cancel(
                    (e - 2) ** (-weights[row]) * joint_step[row, column]
                    * e ** weights[column]
                )
    gauge = canonical_gauge(z)
    canonical = gauge.inv() * weighted * gauge
    print("stage: canonical", flush=True)

    low = -3
    canonical_series = coefficient_matrices(canonical, e, low, 1)
    print("stage: coefficients", flush=True)
    a1 = canonical_series[1]
    a0 = canonical_series[0]
    complement = list(range(1, 10))
    nilpotent = a1.extract(complement, complement)
    slope = -12 * z**2
    resolvent = (slope * sp.eye(9) - nilpotent).inv()
    x = sp.zeros(10)
    x[0, 1:10] = -a0.extract([0], complement) * resolvent
    x[1:10, 0] = resolvent * a0.extract(complement, [0])

    # Work through e^-3.  A left/right degree-one polynomial shear means this
    # determines the final layers through e^-1 exactly.
    h_in = {0: sp.eye(10), -1: x}
    h_out = {0: sp.eye(10)}
    # X/(e-2)=sum_{j>=1}2^(j-1) X e^-j.
    for degree in range(1, -low + 2):
        h_out[-degree] = 2 ** (degree - 1) * x
    h_out_inverse = inverse_unit_series(h_out, low - 1)
    schur_series = series_multiply(
        series_multiply(h_out_inverse, canonical_series, low - 1, 1),
        h_in, low - 1, 1,
    )
    print("stage: schur", flush=True)

    enlarged = [2, 1, 3]
    q_step = enlarged_step(e, z)
    c = q_step[:2, :2]
    d = q_step[2, :2]
    d1 = sp.Matrix([[0, 1]])
    d0 = (d - e * d1).applyfunc(sp.factor)
    inverse_gap = (10 * sp.eye(2) + c).inv()
    q1 = (d1 * inverse_gap).applyfunc(sp.factor)
    q0 = ((d0 + 2 * q1 * c) * inverse_gap).applyfunc(sp.factor)

    n1 = sp.zeros(10)
    n0 = sp.zeros(10)
    n1[3, 2], n1[3, 1] = q1[0, 0], q1[0, 1]
    n0[3, 2], n0[3, 1] = q0[0, 0], q0[0, 1]
    # Q(e)=I+eN1+N0 and N_i N_j=0.  Q(e-2)^-1=I-(e-2)N1-N0.
    q_in = {1: n1, 0: sp.eye(10) + n0}
    q_out_inverse = {1: -n1, 0: sp.eye(10) + 2 * n1 - n0}
    final_series = series_multiply(
        series_multiply(q_out_inverse, schur_series, low, 2),
        q_in, low, 2,
    )
    print("stage: final", flush=True)

    rest = [0, 4, 5, 6, 7, 8, 9]
    support = {}
    for power in range(2, -2, -1):
        block_er = final_series[power].extract(enlarged, rest)
        block_re = final_series[power].extract(rest, enlarged)
        support[power] = {
            "R_source_to_E_target": [(enlarged[r], rest[c], sp.factor(block_er[r, c]))
                       for r in range(3) for c in range(7) if block_er[r, c] != 0],
            "E_source_to_R_target": [(rest[r], enlarged[c], sp.factor(block_re[r, c]))
                       for r in range(7) for c in range(3) if block_re[r, c] != 0],
        }

    expected_order_zero_er = [
        (3, 0, sp.Rational(201775, 297)),
        (3, 4, sp.Rational(40, 297)),
        (3, 5, -sp.Rational(619, 297)),
    ]
    expected_order_zero_re = [
        (0, 2, -sp.Rational(1168, 33)),
        (0, 1, -sp.Rational(1241, 22)),
        (4, 2, -sp.Rational(584, 495)),
        (4, 1, -sp.Rational(43, 330)),
        (5, 2, -sp.Rational(116, 99)),
        (5, 1, sp.Rational(1, 132)),
    ]
    assert support[2] == {
        "R_source_to_E_target": [], "E_source_to_R_target": []
    }
    assert support[1] == {
        "R_source_to_E_target": [], "E_source_to_R_target": []
    }
    assert support[0]["R_source_to_E_target"] == expected_order_zero_er
    assert support[0]["E_source_to_R_target"] == expected_order_zero_re

    enlarged_l1 = final_series[1].extract(enlarged, enlarged)
    assert enlarged_l1 == sp.Matrix([
        [0, 0, 0],
        [0, 0, 0],
        [sp.Rational(64, 9801), sp.Rational(34, 3267), 0],
    ])
    assert enlarged_l1**2 == sp.zeros(3)
    leading_covector = sp.Matrix([[sp.Rational(64, 9801),
                                  sp.Rational(34, 3267)]])
    reverse_rows = {
        4: sp.Matrix([[-sp.Rational(584, 495), -sp.Rational(43, 330)]]),
        5: sp.Matrix([[-sp.Rational(116, 99), sp.Rational(1, 132)]]),
    }
    resonant_cokernel = {
        index: sp.factor(leading_covector[0, 0] * row[0, 1]
                         - leading_covector[0, 1] * row[0, 0])
        for index, row in reverse_rows.items()
    }
    assert resonant_cokernel == {
        4: sp.Rational(112, 9801),
        5: sp.Rational(40, 3267),
    }

    # Positive Laurent layers of the genuine four-step transfer.  Layers
    # below e^-1 cannot contribute to powers e^2 or higher in four factors.
    four_series = {0: sp.eye(10)}
    for step in range(4):
        shifted = {
            1: final_series[1],
            0: final_series[0] - 2 * step * final_series[1],
            -1: final_series[-1],
        }
        four_series = series_multiply(shifted, four_series, -4, 4)
    projected_positive = {
        power: four_series[power].extract(enlarged, enlarged).applyfunc(sp.factor)
        for power in (4, 3, 2)
    }
    projected_positive_support = {
        power: [(r, c, projected_positive[power][r, c])
                for r in range(3) for c in range(3)
                if projected_positive[power][r, c] != 0]
        for power in (4, 3, 2)
    }
    assert projected_positive_support[4] == []
    assert projected_positive_support[3] == []
    assert projected_positive_support[2] == [
        (2, 0, -sp.Rational(60332339200, 1089)),
        (2, 1, -sp.Rational(32051555200, 363)),
    ]

    # Exterior powers of the projected 3 by 3 positive-leading coefficient.
    # The e^2 matrix is the first nonzero layer if the e^4/e^3 layers vanish.
    e2 = projected_positive[2]
    exterior_two_e4 = sp.Matrix([
        [e2.extract(rows, cols).det()
         for cols in ((0, 1), (0, 2), (1, 2))]
        for rows in ((0, 1), (0, 2), (1, 2))
    ]).applyfunc(sp.factor)

    print({
        "enlarged_indices": enlarged,
        "remaining_indices": rest,
        "cross_layer_support": support,
        "final_enlarged_leading_layers": {
            power: final_series[power].extract(enlarged, enlarged).applyfunc(sp.factor)
            for power in (1, 0, -1)
        },
        "four_step_projected_positive_support": projected_positive_support,
        "same_slope_resonant_cokernel_on_coordinates_4_5": resonant_cokernel,
        "lambda2_leading_candidate_from_e2": exterior_two_e4,
        "lambda3_leading_candidate_from_e2": sp.factor(e2.det()),
    })


if __name__ == "__main__":
    main()
