"""Exact audit of the proposed T2 six-channel asymptotic reduction.

There are two deliberately separated statements.

* For the colour-frozen eight-dimensional kernel transfer, a mixed
  12-dimensional exterior quotient is exact.  A rational moving gauge then
  splits it formally into six expanding and six contracting channels through
  relative error O(e^-2).
* The actual Q-initial chain also changes colour.  Its colour connection has
  nonzero quotient-to-kernel and kernel-to-quotient blocks and is not a small
  perturbation in the same gauge.  Hence the colour-frozen six-channel result
  is not promoted to an asymptotic for the actual defect minor.

No conclusion in this file is obtained by fitting values of the defect
sequence.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_defect_quotient_minor import missing_coordinate_constraints
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_weighted_kernel_block import polynomial_kernel_solution


def laurent_coefficients(matrix, variable, inverse, count):
    return [
        matrix.applyfunc(
            lambda value: sp.expand(
                sp.series(value.subs(variable, 1 / inverse), inverse, 0, count)
                .removeO()
            ).coeff(inverse, power)
        )
        for power in range(count)
    ]


def exterior_square(matrix):
    pairs = list(combinations(range(matrix.rows), 2))
    compound = sp.Matrix(
        len(pairs),
        len(pairs),
        lambda row, column: (
            matrix[pairs[row][0], pairs[column][0]]
            * matrix[pairs[row][1], pairs[column][1]]
            - matrix[pairs[row][0], pairs[column][1]]
            * matrix[pairs[row][1], pairs[column][0]]
        ),
    )
    return pairs, compound


def rational_order(value, variable):
    if value == 0:
        return -sp.oo
    numerator, denominator = sp.fraction(sp.cancel(value))
    return sp.degree(numerator, variable) - sp.degree(denominator, variable)


def row_spaces_equal(left, right):
    return left.col_join(right).rank() == left.rank() == right.rank()


def defect_kernel_covectors(B, kernel):
    constraints, _ = missing_coordinate_constraints(B)
    colour = (B + 1) // 2
    gauge = diagonal_powers(sp.Integer(colour), UPPER_COL_J)
    return (constraints * gauge.inv() * kernel).applyfunc(sp.cancel)


def main():
    e, _, kernel, numerator, denominator = polynomial_kernel_solution()
    t = sp.symbols("t")
    root6 = sp.sqrt(6)
    rho = -5 - 2 * root6
    sigma = -5 + 2 * root6

    flag = constant_flag_basis()
    flagged = (flag.inv() * numerator * flag / denominator).applyfunc(sp.cancel)
    hyperbolic = flagged[:2, :2]
    near = flagged[2:, 2:]

    # This is a genuine difference gauge: the target uses e-2.  Therefore
    # pointwise characteristic roots of hyperbolic are not invariant data.
    shear = sp.Matrix([[1, 0], [e, 1]])
    regular_hyperbolic = (
        shear.subs(e, e - 2).inv() * hyperbolic * shear
    ).applyfunc(sp.cancel)
    hyper_series = laurent_coefficients(regular_hyperbolic, e, t, 3)
    assert hyper_series[0] == sp.Matrix([[-5, -3], [-8, -5]])
    spectral_variable = sp.symbols("lambda")
    assert sp.expand(
        hyper_series[0].charpoly(spectral_variable).as_expr()
        - (spectral_variable - rho) * (spectral_variable - sigma)
    ) == 0

    eigenbasis = sp.Matrix(
        [[root6 / 4, -root6 / 4], [1, 1]]
    )
    first_eigen = (
        eigenbasis.inv() * hyper_series[1] * eigenbasis
    ).applyfunc(sp.simplify)
    assert first_eigen == sp.Matrix([[rho, -1], [-1, sigma]])

    correction = sp.Matrix(
        [[0, -root6 / 24], [root6 / 24, 0]]
    )
    formal_gauge = sp.eye(2) + correction / e
    diagonalized = (
        formal_gauge.subs(e, e - 2).inv()
        * eigenbasis.inv()
        * regular_hyperbolic
        * eigenbasis
        * formal_gauge
    ).applyfunc(sp.cancel)
    diagonal_series = laurent_coefficients(diagonalized, e, t, 3)
    assert diagonal_series[0] == sp.diag(rho, sigma)
    assert diagonal_series[1] == sp.diag(rho, sigma)
    # The first off-diagonal leakage is exactly order e^-2.
    assert diagonal_series[2][0, 1] == -root6 / 4
    assert diagonal_series[2][1, 0] == root6 / 4

    near_series = []
    expected_zero = (
        sp.Matrix([[1, 0], [1, 1]]),
        sp.Matrix([[1, 0], [-1, 1]]),
        sp.Matrix([[1, 0], [1, 1]]),
    )
    expected_one = (
        sp.Matrix([[3, 0], [sp.Rational(3, 2), 0]]),
        sp.Matrix([[3, 0], [-3, 3]]),
        sp.Matrix([[3, 0], [sp.Rational(5, 2), 2]]),
    )
    for index in range(3):
        block = near[2 * index : 2 * index + 2,
                     2 * index : 2 * index + 2]
        coefficients = laurent_coefficients(block, e, t, 3)
        assert coefficients[0] == expected_zero[index]
        assert coefficients[1] == expected_one[index]
        near_series.append(coefficients)

    # Exact 12-dimensional quotient: W wedge (K/W), modulo wedge^2 W.
    moving = sp.diag(shear, sp.eye(6))
    regular_flagged = (
        moving.subs(e, e - 2).inv() * flagged * moving
    ).applyfunc(sp.cancel)
    pairs, compound = exterior_square(regular_flagged)
    w_line = pairs.index((0, 1))
    mixed_pairs = [(h, v) for h in range(2) for v in range(2, 8)]
    mixed = [pairs.index(pair) for pair in mixed_pairs]
    allowed = {w_line, *mixed}
    for column in mixed:
        assert all(compound[row, column] == 0
                   for row in range(len(pairs)) if row not in allowed)
    mixed_quotient = compound.extract(mixed, mixed)
    expected_mixed = sp.zeros(12)
    for target_h in range(2):
        for target_v in range(6):
            for source_h in range(2):
                for source_v in range(6):
                    expected_mixed[6 * target_h + target_v,
                                   6 * source_h + source_v] = (
                        regular_hyperbolic[target_h, source_h]
                        * near[target_v, source_v]
                    )
    assert (mixed_quotient - expected_mixed).applyfunc(sp.cancel) == sp.zeros(12)

    # Audit the colour connection in the same moving frame.  It is the exact
    # obstruction to using the preceding six-channel quotient for the actual
    # Q-initial orbit.
    section_variable, _, _, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    full_frame = section.row_join(kernel * flag * moving)
    colour_generator = (
        full_frame.inv(method="DM")
        * sp.diag(*UPPER_COL_J)
        * full_frame
    ).applyfunc(sp.cancel)
    q_to_k = colour_generator[2:, :2]
    k_to_q = colour_generator[:2, 2:]
    assert q_to_k.rank() == 2
    assert k_to_q.rank() == 2
    q_to_k_orders = sorted({
        int(rational_order(value, e)) for value in q_to_k if value != 0
    })
    k_to_q_orders = sorted({
        int(rational_order(value, e)) for value in k_to_q if value != 0
    })
    assert q_to_k_orders == [-1, 0, 2, 3], q_to_k_orders
    assert k_to_q_orders == [0], k_to_q_orders

    # A two-edge positive Newton cycle excludes every diagonal power gauge
    # diag(e^d_i) from making the colour generator bounded.  Indeed the two
    # transformed orders add to the gauge-invariant value 2.
    forward_cycle_order = int(rational_order(colour_generator[4, 0], e))
    backward_cycle_order = int(rational_order(colour_generator[0, 4], e))
    assert (forward_cycle_order, backward_cycle_order) == (2, 0)
    assert rational_order(
        colour_generator[4, 0] * colour_generator[0, 4], e
    ) == 2

    # The simplest Evans/Wronskian proposal would identify adjacent
    # parity-specific defect covector planes by N_e or N_e^-1.  These are
    # exact bounded checks only; they are not a symbolic all-B exclusion.
    evans_checks = []
    kernel_transfer = numerator / denominator
    for B in range(5, 13):
        low = defect_kernel_covectors(B, kernel)
        high = defect_kernel_covectors(B + 2, kernel)
        step = kernel_transfer.subs(e, B + 2)
        ranks = (
            (low * step).col_join(high).rank(),
            low.col_join(high * step).rank(),
            (low * step.inv()).col_join(high).rank(),
            low.col_join(high * step.inv()).rank(),
        )
        assert ranks == (4, 4, 4, 4)
        evans_checks.append((B, ranks))

    print({
        "pointwise_hyperbolic_roots_not_BT_invariant": True,
        "regularized_hyperbolic_limit": hyper_series[0],
        "regularized_exponential_roots": (rho, sigma),
        "formal_relative_inverse_e_coefficients": (1, 1),
        "formal_off_diagonal_first_order": sp.zeros(2),
        "formal_off_diagonal_second_order": (
            diagonal_series[2][0, 1], diagonal_series[2][1, 0]
        ),
        "exact_colour_frozen_mixed_quotient_dimension": 12,
        "formal_expanding_channel_dimension": 6,
        "near_unipotent_limits": expected_zero,
        "near_inverse_e_coefficients": expected_one,
        "colour_quotient_to_kernel_rank": q_to_k.rank(),
        "colour_kernel_to_quotient_rank": k_to_q.rank(),
        "colour_quotient_to_kernel_orders": q_to_k_orders,
        "colour_kernel_to_quotient_orders": k_to_q_orders,
        "diagonal_power_gauge_positive_cycle": (
            "quotient coordinate 0 -> kernel coordinate 4 -> quotient "
            "coordinate 0", forward_cycle_order + backward_cycle_order
        ),
        "bounded_diagonal_power_joint_gauge": False,
        "actual_six_channel_closure": False,
        "candidate_bare_kernel_power": "at most one from each 2x2 Jordan block",
        "evans_adjacent_plane_checks_B_5_to_12": evans_checks,
        "evans_all_B_claim": False,
        "remaining_obstruction": (
            "construct a joint mode-colour moving frame whose induced exterior "
            "connection preserves a six-dimensional leading quotient, or retain "
            "the larger coupled quotient/kernel system and prove its endpoint "
            "amplitude nonzero"
        ),
    })


if __name__ == "__main__":
    main()
