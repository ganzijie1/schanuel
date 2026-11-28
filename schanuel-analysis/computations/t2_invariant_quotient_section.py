"""Construct a symbolic invariant section of the fixed T2 quotient.

We solve B_e R_e = A_e R_e C and Q R_e = I without forming the generic
transfer A_e^{-1} B_e.  A solution splits the normalized regular-mode
transfer into its fixed two-dimensional quotient and an eight-dimensional
kernel action at each parameter.
"""

from __future__ import annotations

import sympy as sp

from t2_color_gauge_structure import mode_core
from t2_corrected_mode_spectral import constant_data, mode_frame


def construct_section():
    e = sp.symbols("e", nonzero=True)
    upper, graph = constant_data()
    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    pencil_left = delta_left * mode_frame(upper, e - 2)
    pencil_right = delta_right * mode_frame(upper, e)

    quotient = sp.Matrix(
        [
            [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, sp.Rational(3, 4), sp.Rational(1, 2),
             sp.Rational(1, 4), 0, 0],
        ]
    )
    action = sp.Matrix([[-5, 48], [sp.Rational(1, 2), -5]])

    variables = sp.symbols("r0:20")
    section = sp.Matrix(10, 2, variables)
    residual = pencil_right * section - pencil_left * section * action
    equations = list(residual) + list(quotient * section - sp.eye(2))
    coefficient_matrix, right_hand_side = sp.linear_eq_to_matrix(
        equations, variables
    )
    solution = sp.linsolve((coefficient_matrix, right_hand_side), variables)
    solution_tuple = next(iter(solution))
    assert not any(value.free_symbols - {e} for value in solution_tuple)
    section = sp.Matrix(10, 2, solution_tuple).applyfunc(sp.factor)

    assert (quotient * section).applyfunc(sp.factor) == sp.eye(2)
    assert (
        pencil_right * section - pencil_left * section * action
    ).applyfunc(sp.factor) == sp.zeros(10, 2)

    numerator_degrees = []
    denominator_degrees = []
    for value in section:
        numerator, denominator = sp.fraction(sp.cancel(value))
        numerator_degrees.append(sp.Poly(numerator, e).degree())
        denominator_degrees.append(sp.Poly(denominator, e).degree())

    return e, quotient, action, section, max(numerator_degrees), max(denominator_degrees)


def main() -> None:
    e, quotient, action, section, max_num_degree, max_den_degree = construct_section()
    kernel_coordinate_rows = (1, 2, 3, 5, 6, 7, 8, 9)
    section_drift = section - section.subs(e, e - 2)
    assert (quotient * section_drift).applyfunc(sp.factor) == sp.zeros(2, 2)
    connection_shear = section_drift.extract(kernel_coordinate_rows, range(2))
    connection_shear = connection_shear.applyfunc(sp.factor)
    shear_degrees = []
    shear_orders = []
    for value in connection_shear:
        numerator, denominator = sp.fraction(sp.cancel(value))
        numerator_degree = sp.Poly(numerator, e).degree()
        denominator_degree = sp.Poly(denominator, e).degree()
        shear_degrees.append((numerator_degree, denominator_degree))
        shear_orders.append(numerator_degree - denominator_degree)

    kernel_weights = (2, 0, 2, 3, 3, 3, 2, 3)
    weighted_shear_orders = []
    for row, weight in enumerate(kernel_weights):
        for column in range(2):
            value = sp.cancel(connection_shear[row, column] / e**weight)
            if value == 0:
                continue
            numerator, denominator = sp.fraction(value)
            weighted_shear_orders.append(
                sp.Poly(numerator, e).degree() - sp.Poly(denominator, e).degree()
            )
    assert max(weighted_shear_orders) <= -1

    common_section_denominator = 9 * e**4 - 36 * e**3 + 36 * e**2 - 8
    shift = sp.symbols("shift", nonnegative=True)
    shifted_denominator = sp.Poly(
        sp.expand(common_section_denominator.subs(e, shift + 6)), shift
    )
    assert all(value > 0 for value in shifted_denominator.all_coeffs())
    print(
        {
            "section": section,
            "max_numerator_degree": max_num_degree,
            "max_denominator_degree": max_den_degree,
            "quotient_section_identity": True,
            "intertwining_identity": True,
            "section_denominator_positive_for_e_ge_6": True,
            "connection_form": "[[I_2,0],[Z_e,I_8]]",
            "connection_shear": connection_shear,
            "max_connection_numerator_degree": max(pair[0] for pair in shear_degrees),
            "max_connection_denominator_degree": max(pair[1] for pair in shear_degrees),
            "max_connection_polynomial_order": max(shear_orders),
            "kernel_coordinate_weights": kernel_weights,
            "max_weighted_connection_order": max(weighted_shear_orders),
            "weighted_connection_decay": "O(1/e)",
        }
    )


if __name__ == "__main__":
    main()
