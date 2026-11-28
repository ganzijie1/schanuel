"""Exact invariant-flag audit for the corrected eight-dimensional T2 kernel."""

from __future__ import annotations

import sympy as sp

from t2_corrected_mode_spectral import expected_factors
from t2_weighted_kernel_block import WEIGHTS, polynomial_kernel_solution


def hyperbolic_plane():
    return sp.Matrix(
        [
            [-3, 0],
            [0, 0],
            [1, 0],
            [0, 3],
            [0, -3],
            [0, 1],
            [1, 0],
            [0, 1],
        ]
    )


def constant_flag_basis():
    plane = hyperbolic_plane()
    initial_columns = [plane[:, 0], plane[:, 1]]
    initial_columns.extend(sp.eye(8)[:, index] for index in range(6))
    initial = sp.Matrix.hstack(*initial_columns)
    assert initial.det() != 0

    # Three eigenspaces of a common quotient-commutant element.  The columns
    # are ordered by eigenvalues 3/2, 1/2, -3/2.
    quotient_blocks = sp.Matrix.hstack(
        sp.Matrix([[1, 0], [0, 0], [0, 0], [0, -2], [0, 1], [0, 0]]),
        sp.Matrix([[-3, 0], [0, 0], [1, 0], [0, -5], [0, 3], [0, 1]]),
        sp.Matrix([[-2, 0], [1, 0], [0, 0], [0, 3], [0, -3], [0, 1]]),
    )
    assert quotient_blocks.det() == -4
    return initial * sp.diag(sp.eye(2), quotient_blocks)


def monic_coefficients(factor, variable):
    coefficients = sp.Poly(factor, variable).all_coeffs()
    return tuple(sp.cancel(value / coefficients[0]) for value in coefficients)


def main():
    e, _, _, numerator, denominator = polynomial_kernel_solution()
    x = sp.symbols("x")
    plane = hyperbolic_plane()
    basis = constant_flag_basis()
    transformed_numerator = (basis.inv() * numerator * basis).applyfunc(sp.cancel)

    # Exact 2+2+2+2 block upper-triangular flag.  Only extensions into the
    # first (hyperbolic) block remain.
    support = []
    for row_block in range(4):
        row = []
        for column_block in range(4):
            block = transformed_numerator[
                2 * row_block : 2 * row_block + 2,
                2 * column_block : 2 * column_block + 2,
            ]
            row.append(block != sp.zeros(2))
            if row_block > 0 and column_block != row_block:
                assert block == sp.zeros(2)
        support.append(tuple(row))

    blocks = [
        transformed_numerator[2 * index : 2 * index + 2,
                              2 * index : 2 * index + 2] / denominator
        for index in range(4)
    ]
    block_characters = []
    factors = expected_factors(x, e)[1:]
    factor_assignment = []
    for block in blocks:
        character = monic_coefficients(block.charpoly(x).as_expr(), x)
        block_characters.append(character)
        matches = [
            index for index, factor in enumerate(factors)
            if character == monic_coefficients(factor, x)
        ]
        assert len(matches) == 1
        factor_assignment.append(matches[0] + 1)
    assert factor_assignment[0] == 4
    assert sorted(factor_assignment) == [1, 2, 3, 4]

    # Every internal two-area line has zero BT exponential slope.  The
    # displayed powers give elementary telescoping polynomial bounds.
    determinant_powers = (3, 2, 3, 1)
    determinant_bounds = []
    shift = sp.symbols("shift", nonnegative=True)
    for factor, power in zip(factors, determinant_powers):
        leading_coefficient, _, constant_coefficient = sp.Poly(factor, x).all_coeffs()
        difference = sp.expand(
            e**power * leading_coefficient
            - (e - 2) ** power * constant_coefficient
        )
        shifted = sp.Poly(difference.subs(e, shift + 6), shift)
        assert all(value >= 0 for value in shifted.all_coeffs())
        assert any(value > 0 for value in shifted.all_coeffs())
        determinant_bounds.append(power)

    hyperbolic_action = blocks[0].applyfunc(sp.factor)
    assert (numerator * plane - denominator * plane * hyperbolic_action).applyfunc(
        sp.cancel
    ) == sp.zeros(8, 2)

    expected_action = sp.Matrix(
        [
            [
                (18 * e**3 - 66 * e**2 + 78 * e - 29)
                / (6 * e**2 - 18 * e + 13),
                -6 * (3 * e**2 - 6 * e + 2)
                / (6 * e**2 - 18 * e + 13),
            ],
            [
                18 * (e - 1) ** 4 / (6 * e**2 - 18 * e + 13),
                -(18 * e**3 - 42 * e**2 + 30 * e - 7)
                / (6 * e**2 - 18 * e + 13),
            ],
        ]
    )
    assert (hyperbolic_action - expected_action).applyfunc(sp.cancel) == sp.zeros(2)

    a = 6 * e**2 - 18 * e + 13
    determinant = sp.factor(hyperbolic_action.det())
    assert determinant == (6 * e**2 - 6 * e + 1) / a
    assert sp.expand(e * a - (e - 2) * (6 * e**2 - 6 * e + 1)) == 2

    weighted_plane = sp.diag(*[e ** (-weight) for weight in WEIGHTS]) * plane
    area_squared = sp.factor((weighted_plane.T * weighted_plane).det())
    assert area_squared == 220 / e**10
    # On the regular domain e>=6 the positive square root of the area ratio
    # is e^5/(e-2)^5.
    normalized_area_gain = sp.factor(determinant * e**5 / (e - 2) ** 5)
    assert normalized_area_gain == (
        e**5 * (6 * e**2 - 6 * e + 1)
        / ((e - 2) ** 5 * a)
    )

    # The exact identity above gives det(C_e)<e/(e-2), hence the normalized
    # Pluecker gain is <(e/(e-2))^6 and telescopes polynomially.
    print(
        {
            "fixed_hyperbolic_plane": plane,
            "constant_flag_basis_determinant": basis.det(),
            "block_support": support,
            "factor_assignment": factor_assignment,
            "internal_area_telescope_powers_f1_to_f4": determinant_bounds,
            "internal_area_BT_exponential_slopes": (0, 0, 0, 0),
            "hyperbolic_action": hyperbolic_action,
            "hyperbolic_determinant": determinant,
            "weighted_plane_area_squared": area_squared,
            "normalized_area_gain": normalized_area_gain,
            "gain_bound": "g_e < (e/(e-2))^6 for integer e>=6",
            "product_bound": "prod g_e < (e_top/e_bottom)^6",
            "full_kernel_rational_splitting": False,
        }
    )


if __name__ == "__main__":
    main()
