"""Exact spectral audit for the correctly indexed T2 mode transfer.

The source of truth is the raw local solve on the triple (e-2,e-1,e).
Only after exact calibration against that solve do we form the generalized
pencil

    x Delta_(e-2) S_(e-2) - Delta_(e-1) S_e.

The implementation avoids a generic symbolic 10 by 10 inverse.
"""

import sympy as sp

from t2_color_gauge_structure import mode_core
from t2_local_graph_gauge import (
    UPPER_COL_J,
    UPPER_COL_M,
    UPPER_ROW_M,
    diagonal_powers,
)
from t2_local_mode_pair_determinant import selected_mode_block


def mode_frame(upper_constant, mode):
    return (
        diagonal_powers(mode, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(mode, UPPER_COL_M)
    )


def constant_data():
    base = selected_mode_block(1, 1)
    upper = base[:10, :]
    graph = base[10:, :] * upper.inv(method="DM")
    return upper, graph


def corrected_step(upper, graph, right_mode):
    e = sp.Integer(right_mode)
    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    return (
        mode_frame(upper, e - 2).inv(method="DM")
        * delta_left.inv(method="DM")
        * delta_right
        * mode_frame(upper, e)
    )


def raw_regular_transfer(color, right_mode):
    j = sp.Integer(color)
    e = sp.Integer(right_mode)
    left = selected_mode_block(j, e - 2)
    middle = selected_mode_block(j, e - 1)
    right = selected_mode_block(j, e)
    return (left.row_join(middle).inv(method="DM") * (-right))[:10, :]


def calibrated_data():
    upper, graph = constant_data()
    for color, right_mode in ((2, 6), (3, 8), (5, 12)):
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        expected = gauge.inv() * corrected_step(
            upper, graph, right_mode
        ) * gauge
        assert raw_regular_transfer(color, right_mode) == expected
    return upper, graph


def expected_factors(x, e):
    return (
        x**2 + 10 * x + 1,
        (e - 2) ** 2 * (2 * e**2 - 6 * e + 5) * x**2
        - 2 * (2 * e**4 - 8 * e**3 + 7 * e**2 + 2 * e - 2) * x
        + e**2 * (2 * e**2 - 2 * e + 1),
        (2 * e - 3) * (e**2 - 3 * e + 3) * x**2
        - 2 * (e - 1) * (2 * e**2 - 4 * e - 1) * x
        + (2 * e - 1) * (e**2 - e + 1),
        (e - 2) * (2 * e - 3) * (3 * e**2 - 9 * e + 8) * x**2
        - 4 * e * (e - 2) * (3 * e**2 - 6 * e + 2) * x
        + e * (2 * e - 1) * (3 * e**2 - 3 * e + 2),
        (6 * e**2 - 18 * e + 13) * x**2
        + 2 * (12 * e**2 - 24 * e + 11) * x
        + 6 * e**2 - 6 * e + 1,
    )


def positive_after_shift(polynomial, variable, shift=6):
    shifted = sp.Poly(sp.expand(polynomial.subs(variable, variable + shift)), variable)
    return all(coefficient >= 0 for coefficient in shifted.all_coeffs()) and any(
        coefficient > 0 for coefficient in shifted.all_coeffs()
    )


def integral_polynomial_matrix(matrix, variable, scale):
    result = matrix.applyfunc(lambda value: sp.cancel(scale * value))
    degree = 0
    coefficient_l1 = 0
    for value in result:
        polynomial = sp.Poly(value, variable)
        assert all(sp.denom(coefficient) == 1 for coefficient in polynomial.all_coeffs())
        if value != 0:
            degree = max(degree, polynomial.degree())
        coefficient_l1 = max(
            coefficient_l1,
            sum(abs(int(coefficient)) for coefficient in polynomial.all_coeffs()),
        )
    return result, degree, coefficient_l1


def main():
    # This call performs three exact raw 20 x 20 solve calibrations before
    # any spectral calculation is admitted.
    upper, graph = calibrated_data()
    x, e = sp.symbols("x e")
    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    pencil = (
        x * delta_left * mode_frame(upper, e - 2)
        - delta_right * mode_frame(upper, e)
    )
    determinant = sp.factor(pencil.det(method="domain-ge"))
    quadratics = expected_factors(x, e)
    assert sp.cancel(
        determinant - sp.prod(quadratics) / sp.Integer(1_492_992)
    ) == 0
    data = []
    for factor in quadratics:
        a, b, c = sp.Poly(factor, x).all_coeffs()
        data.append(
            {
                "a": sp.factor(a),
                "b": sp.factor(b),
                "c": sp.factor(c),
                "disc": sp.factor(b**2 - 4 * a * c),
            }
        )
    determinant_ratio = sp.factor(
        sp.prod(item["c"] for item in data)
        / sp.prod(item["a"] for item in data)
    )

    expected_discriminants = (
        96,
        -16
        * (e - 1) ** 2
        * (3 * e**4 - 12 * e**3 + 12 * e**2 - 1),
        -4 * (15 * e**4 - 60 * e**3 + 84 * e**2 - 48 * e + 8),
        -12 * e * (e - 2) * (e - 1) ** 2 * (21 * e**2 - 42 * e + 16),
        432 * (e - 1) ** 4,
    )
    assert all(
        sp.expand(item["disc"] - expected) == 0
        for item, expected in zip(data, expected_discriminants)
    )

    # On the actual regular-chain domain e >= 6, factors 2--4 are nonreal
    # conjugate pairs of modulus < 4.
    assert positive_after_shift(3 * e**4 - 12 * e**3 + 12 * e**2 - 1, e)
    assert positive_after_shift(
        15 * e**4 - 60 * e**3 + 84 * e**2 - 48 * e + 8, e
    )
    assert positive_after_shift(21 * e**2 - 42 * e + 16, e)
    for item in data[1:4]:
        assert positive_after_shift(16 * item["a"] - item["c"], e)

    # Factor 5 has two negative real roots, both of modulus < 6.
    final = data[4]
    assert positive_after_shift(final["a"], e)
    assert positive_after_shift(final["b"], e)
    assert positive_after_shift(final["c"], e)
    assert positive_after_shift(12 * final["a"] - final["b"], e)
    assert positive_after_shift(
        36 * final["a"] - 6 * final["b"] + final["c"], e
    )

    # Thus -5-2 sqrt(6) is the unique eigenvalue of spectral-radius modulus.
    # A proper closed pointed invariant cone would force the positive spectral
    # radius itself to be an eigenvalue, so no such one-step cone exists.

    # Polynomial reciprocal-height certificate.  Write the pencil x A-B.
    # Multiplication by 12 clears every coefficient denominator; A' and B'
    # are integral polynomial matrices of degree at most three.  Cramer's rule
    # then gives numerator degree <= 30 and denominator degree 13 for M^-1.
    a_matrix = delta_left * mode_frame(upper, e - 2)
    b_matrix = delta_right * mode_frame(upper, e)
    a_integral, a_degree, a_l1 = integral_polynomial_matrix(a_matrix, e, 12)
    b_integral, b_degree, b_l1 = integral_polynomial_matrix(b_matrix, e, 12)
    assert (a_degree, b_degree, a_l1, b_l1) == (3, 3, 2286, 2274)
    det_b_integral = sp.factor(12**10 * sp.prod(item["c"] for item in data) / 1_492_992)
    assert sp.expand(det_b_integral - b_integral.det(method="domain-ge")) == 0
    assert sp.LC(sp.Poly(det_b_integral, e)) > 0
    assert sp.degree(det_b_integral, e) == 13

    # Elementary factorwise inequalities give det(B') >= 5*41472*e^13.
    assert positive_after_shift(2 * e**2 - 2 * e + 1 - e**2, e)
    assert positive_after_shift(2 * e - 1 - e, e)
    assert positive_after_shift(2 * (e**2 - e + 1) - e**2, e)
    assert positive_after_shift(3 * e**2 - 3 * e + 2 - 2 * e**2, e)
    assert positive_after_shift(6 * e**2 - 6 * e + 1 - 5 * e**2, e)
    assert sp.factor(
        det_b_integral / sp.prod(item["c"] for item in data)
    ) == 41_472

    numerator_evaluation_constant = 10 * sp.factorial(9) * b_l1**9 * a_l1
    inverse_norm_constant = sp.Rational(
        numerator_evaluation_constant, 5 * 41_472
    )
    denominator_l1 = sum(
        abs(int(coefficient))
        for coefficient in sp.Poly(det_b_integral, e).all_coeffs()
    )

    print(
        {
            "raw_solve_calibrations": 3,
            "pencil_factor_degrees": tuple(sp.degree(factor, x) for factor in quadratics),
            "factors": quadratics,
            "discriminants": expected_discriminants,
            "det_M_e": determinant_ratio,
            "regular_domain": "integer e >= 6",
            "unique_spectral_radius_eigenvalue": "-5-2*sqrt(6)",
            "positive_real_eigenvalue": False,
            "proper_closed_pointed_invariant_cone": False,
            "inverse_entry_numerator_degree_bound": 30,
            "inverse_common_denominator_degree": 13,
            "inverse_rational_height_bound": (
                max(numerator_evaluation_constant, denominator_l1),
                "* e^30",
            ),
            "inverse_max_entry_bound": (inverse_norm_constant, "* e^17"),
        }
    )


if __name__ == "__main__":
    main()
