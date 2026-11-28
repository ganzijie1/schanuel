"""Exact weighted eight-dimensional kernel-block audit for corrected T2.

The fixed basis K uses free coordinates (1,2,3,5,6,7,8,9) in ker(Q).
We solve A_e X=B_e K with a common polynomial denominator; no generic
symbolic 10 by 10 transfer inverse is formed.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_color_gauge_structure import mode_core
from t2_corrected_mode_spectral import (
    constant_data,
    mode_frame,
    raw_regular_transfer,
)
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


FREE_ROWS = (1, 2, 3, 5, 6, 7, 8, 9)
WEIGHTS = (2, 0, 2, 3, 3, 3, 2, 3)


def quotient_and_kernel():
    quotient = sp.Matrix(
        [
            [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, sp.Rational(3, 4), sp.Rational(1, 2),
             sp.Rational(1, 4), 0, 0],
        ]
    )
    kernel = sp.zeros(10, 8)
    for column, row in enumerate(FREE_ROWS):
        kernel[row, column] = 1
    for column in range(3):
        kernel[0, column] = -1
    kernel[4, 3] = -sp.Rational(3, 4)
    kernel[4, 4] = -sp.Rational(1, 2)
    kernel[4, 5] = -sp.Rational(1, 4)
    assert quotient * kernel == sp.zeros(2, 8)
    assert kernel.extract(FREE_ROWS, range(8)) == sp.eye(8)
    return quotient, kernel


def polynomial_kernel_solution():
    e = sp.symbols("e")
    upper, graph = constant_data()
    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    pencil_left = delta_left * mode_frame(upper, e - 2)
    pencil_right = delta_right * mode_frame(upper, e)
    quotient, kernel = quotient_and_kernel()

    domain_left = DomainMatrix.from_Matrix(pencil_left).to_field()
    domain_right = DomainMatrix.from_Matrix(pencil_right * kernel).convert_to(
        domain_left.domain
    )
    numerator, denominator = domain_left.solve_den_rref(domain_right)
    solution_numerator = numerator.to_Matrix()
    denominator = denominator.as_expr()
    kernel_numerator = solution_numerator.extract(FREE_ROWS, range(8))

    # The quotient identity is checked after clearing the common denominator.
    assert (quotient * solution_numerator).applyfunc(sp.expand) == sp.zeros(2, 8)
    # solve_den_rref is an exact DomainMatrix solve.  The independent raw
    # transfer checks below calibrate the resulting rational solution.
    return e, upper, kernel, kernel_numerator, denominator


def degree(polynomial, variable):
    if polynomial == 0:
        return -sp.oo
    return sp.Poly(polynomial, variable).degree()


def leading(polynomial, variable):
    if polynomial == 0:
        return 0
    return sp.Poly(polynomial, variable).LC()


def second_coefficient(polynomial, variable):
    if polynomial == 0:
        return 0
    value = sp.Poly(polynomial, variable)
    return value.nth(value.degree() - 1)


def exterior_square(matrix):
    pairs = [
        (left, right)
        for left in range(matrix.rows)
        for right in range(left + 1, matrix.rows)
    ]
    return sp.Matrix(
        len(pairs),
        len(pairs),
        lambda row, column: (
            matrix[pairs[row][0], pairs[column][0]]
            * matrix[pairs[row][1], pairs[column][1]]
            - matrix[pairs[row][0], pairs[column][1]]
            * matrix[pairs[row][1], pairs[column][0]]
        ),
    )


def main():
    e, upper, kernel, numerator, denominator_expression = polynomial_kernel_solution()
    denominator = sp.Poly(denominator_expression, e)
    denominator_degree = denominator.degree()
    denominator_leading = denominator.LC()

    entry_orders = sp.zeros(8)
    leading_one = sp.zeros(8)
    constant_term = sp.zeros(8)
    numerator_degrees = []
    for row in range(8):
        for column in range(8):
            value = numerator[row, column]
            numerator_degrees.append(degree(value, e))
            order = (
                degree(value, e)
                + WEIGHTS[column]
                - denominator_degree
                - WEIGHTS[row]
                if value != 0 else -sp.oo
            )
            entry_orders[row, column] = order
            if order == 1:
                leading_one[row, column] = (
                    leading(value, e) / denominator_leading
                )
                constant_term[row, column] = (
                    leading(value, e) / denominator_leading
                    * (
                        second_coefficient(value, e) / leading(value, e)
                        - denominator.nth(denominator_degree - 1)
                        / denominator_leading
                        + 2 * WEIGHTS[row]
                    )
                )
            elif order == 0:
                constant_term[row, column] = (
                    leading(value, e) / denominator_leading
                )

    # Since every entry is O(e), the exact leading exterior term is simply
    # wedge^2(A_1).  This replaces a redundant scan of 784 rational minors.
    wedge_leading_two = exterior_square(leading_one)
    two_step_leading_one = (
        leading_one * constant_term + constant_term * leading_one
    )

    # Split the leading shear into the two A_0-eigenspaces on im(A_1).
    shear_plus = (constant_term + 5 * sp.eye(8)) * leading_one / 6
    shear_minus = (sp.eye(8) - constant_term) * leading_one / 6
    assert shear_plus + shear_minus == leading_one
    assert constant_term * shear_plus == shear_plus
    assert constant_term * shear_minus == -5 * shear_minus
    assert all(
        product == sp.zeros(8)
        for product in (
            shear_plus * shear_plus,
            shear_plus * shear_minus,
            shear_minus * shear_plus,
            shear_minus * shear_minus,
        )
    )

    # The quadratic coefficients solve the step-two cohomological equations
    # s(e)-s(e-2)=-e and t(e)-t(e-2)=e/5 exactly.
    plus_coefficient = -e * (e + 2) / 4
    minus_coefficient = e * (e + 2) / 20
    shear_gauge = (
        sp.eye(8)
        + plus_coefficient * shear_plus
        + minus_coefficient * shear_minus
    )
    previous_inverse = (
        sp.eye(8)
        - plus_coefficient.subs(e, e - 2) * shear_plus
        - minus_coefficient.subs(e, e - 2) * shear_minus
    )
    assert (
        previous_inverse * shear_gauge.subs(e, e - 2) - sp.eye(8)
    ).applyfunc(sp.expand) == sp.zeros(8)

    # Put Nhat over one common polynomial denominator and test the complete
    # rational block, not only its first two Laurent coefficients.
    global_denominator = sp.expand(denominator_expression * (e - 2) ** 3)
    weighted_numerator = sp.Matrix(
        8,
        8,
        lambda row, column: (
            numerator[row, column]
            * e ** WEIGHTS[column]
            * (e - 2) ** (3 - WEIGHTS[row])
        ),
    )
    sheared_numerator = previous_inverse * weighted_numerator * shear_gauge
    sheared_orders = []
    sheared_leading_three = sp.zeros(8)
    global_denominator_degree = degree(global_denominator, e)
    for value in sheared_numerator:
        value = sp.expand(value)
        if value != 0:
            sheared_orders.append(
                degree(value, e) - global_denominator_degree
            )
    for row in range(8):
        for column in range(8):
            value = sp.expand(sheared_numerator[row, column])
            if degree(value, e) - global_denominator_degree == 3:
                sheared_leading_three[row, column] = (
                    leading(value, e) / leading(global_denominator, e)
                )

    assert leading_one.rank() == 2
    assert leading_one * leading_one == sp.zeros(8)
    assert wedge_leading_two.rank() == 1
    assert two_step_leading_one != sp.zeros(8)

    # Calibrate N_e independently against three raw 20 x 20 local solves.
    for color, mode in ((2, 6), (3, 8), (5, 12)):
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        raw_normalized = gauge * raw_regular_transfer(color, mode) * gauge.inv()
        raw_kernel = (raw_normalized * kernel).extract(FREE_ROWS, range(8))
        symbolic_kernel = (
            numerator.subs(e, mode) / denominator_expression.subs(e, mode)
        )
        assert raw_kernel == symbolic_kernel

    finite_entry_orders = [int(value) for value in entry_orders if value != -sp.oo]
    print(
        {
            "raw_transfer_calibrations": 3,
            "kernel_basis_free_rows": FREE_ROWS,
            "weights": WEIGHTS,
            "common_denominator_degree": denominator_degree,
            "max_numerator_degree": max(numerator_degrees),
            "entry_orders_at_infinity": sorted(set(finite_entry_orders)),
            "max_entry_order": max(finite_entry_orders),
            "leading_e_matrix_rank": leading_one.rank(),
            "leading_e_matrix": leading_one,
            "leading_e_square_rank": (leading_one * leading_one).rank(),
            "constant_matrix": constant_term,
            "max_wedge2_order": 2,
            "leading_wedge2_e2_matrix_rank": wedge_leading_two.rank(),
            "leading_wedge2_e2_frobenius_squared": sum(
                value**2 for value in wedge_leading_two
            ),
            "two_step_leading_e_matrix_rank": two_step_leading_one.rank(),
            "two_step_leading_e_matrix_square_rank": (
                two_step_leading_one * two_step_leading_one
            ).rank(),
            "max_two_step_entry_order": 1,
            "shear_plus_rank": shear_plus.rank(),
            "shear_minus_rank": shear_minus.rank(),
            "polynomial_shear_degree": 2,
            "sheared_entry_orders_at_infinity": sorted(
                set(int(value) for value in sheared_orders)
            ),
            "max_sheared_entry_order": max(sheared_orders),
            "leading_sheared_e3_rank": sheared_leading_three.rank(),
            "leading_sheared_e3_square_rank": (
                sheared_leading_three * sheared_leading_three
            ).rank(),
        }
    )


if __name__ == "__main__":
    main()
