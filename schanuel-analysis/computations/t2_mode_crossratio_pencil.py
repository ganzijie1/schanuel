"""INVALIDATED generalized-pencil audit for a misindexed mode cross-ratio.

The symbolic calculation never forms a generic inverse.  If

    Delta_e = H(e + 1) - H(e),
    K_e = Delta_e^{-1} Delta_{e+1},
    M_e = S_{e-2}^{-1} K_e S_e,

then the characteristic numerator of M_e is the determinant of the
generalized pencil

    x Delta_e S_{e-2} - Delta_{e+1} S_e.

Its exact factorization exposes the five moving two-dimensional spectral
blocks while avoiding a circular or expensive symbolic inverse.

This family is not the actual T2 transfer: direct raw-coordinate validation
requires Delta_(e-2)^(-1) Delta_(e-1).  The implementation is retained only
to reproduce the indexing failure and must not be used as a proof certificate.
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


def expected_factors(x, e):
    return (
        x**2 + 10 * x + 1,
        (6 * e**2 + 6 * e + 1) * x**2
        + 2 * (12 * e**2 + 24 * e + 11) * x
        + 6 * e**2 + 18 * e + 13,
        (2 * e + 1) * (e**2 + e + 1) * x**2
        - 2 * (e + 1) * (2 * e**2 + 4 * e - 1) * x
        + (2 * e + 3) * (e**2 + 3 * e + 3),
        (e - 2) ** 2 * (2 * e**2 + 2 * e + 1) * x**2
        - 2 * (2 * e**4 - 9 * e**2 - 14 * e - 26) * x
        + e**2 * (2 * e**2 + 6 * e + 5),
        (e - 2) * (2 * e + 1) * (3 * e**2 + 3 * e + 2) * x**2
        - 4 * (3 * e**4 + 6 * e**3 - 4 * e**2 - 15 * e - 19) * x
        + e * (2 * e + 3) * (3 * e**2 + 9 * e + 8),
    )


def positive_after_shift(polynomial, variable, shift):
    shifted = sp.Poly(sp.expand(polynomial.subs(variable, variable + shift)), variable)
    return all(coefficient > 0 for coefficient in shifted.all_coeffs())


def exact_step(constant_graph, upper_constant, mode):
    mode = sp.Integer(mode)
    delta = mode_core(constant_graph, mode + 1) - mode_core(
        constant_graph, mode
    )
    next_delta = mode_core(constant_graph, mode + 2) - mode_core(
        constant_graph, mode + 1
    )
    return (
        mode_frame(upper_constant, mode - 2).inv(method="DM")
        * delta.inv(method="DM")
        * next_delta
        * mode_frame(upper_constant, mode)
    )


def color_mode_step(constant_graph, upper_constant, color, mode):
    return diagonal_powers(
        sp.Rational(color + 1, color), UPPER_COL_J
    ) * exact_step(constant_graph, upper_constant, mode)


def sign_outer_product(matrix):
    """Return fixed left/right signs if every entry has outer-product sign."""
    assert all(value != 0 for value in matrix)
    left = tuple(1 if matrix[row, 0] > 0 else -1 for row in range(10))
    corner = left[0]
    right = tuple(
        corner * (1 if matrix[0, column] > 0 else -1)
        for column in range(10)
    )
    assert all(
        (1 if matrix[row, column] > 0 else -1) == left[row] * right[column]
        for row in range(10)
        for column in range(10)
    )
    return left, right


def main():
    x, e = sp.symbols("x e")
    block = selected_mode_block(1, 1)
    upper_constant = block[:10, :]
    constant_graph = block[10:, :] * upper_constant.inv(method="DM")

    delta = mode_core(constant_graph, e + 1) - mode_core(constant_graph, e)
    next_delta = mode_core(constant_graph, e + 2) - mode_core(
        constant_graph, e + 1
    )
    pencil = (
        x * delta * mode_frame(upper_constant, e - 2)
        - next_delta * mode_frame(upper_constant, e)
    )
    factors = expected_factors(x, e)
    expected = sp.prod(factors) / sp.Integer(1_492_992)
    determinant = sp.factor(pencil.det(method="domain-ge"))
    assert sp.cancel(determinant - expected) == 0

    discriminants = []
    for factor in factors:
        a, b, c = sp.Poly(factor, x).all_coeffs()
        discriminants.append(sp.factor(b**2 - 4 * a * c))
    expected_discriminants = [
        96,
        432 * (e + 1) ** 4,
        -4 * (15 * e**4 + 60 * e**3 + 84 * e**2 + 48 * e + 8),
        -16
        * (
            3 * e**6
            + 10 * e**5
            + 15 * e**4
            - 52 * e**3
            - 161 * e**2
            - 182 * e
            - 169
        ),
        -4
        * (
            63 * e**6
            + 198 * e**5
            + 219 * e**4
            - 456 * e**3
            - 1968 * e**2
            - 2376 * e
            - 1444
        ),
    ]
    assert all(
        sp.expand(actual - expected) == 0
        for actual, expected in zip(discriminants, expected_discriminants)
    )

    # For e >= 3, the last three factors have nonreal conjugate roots.
    assert positive_after_shift(-discriminants[2] / 4, e, 3)
    assert positive_after_shift(-discriminants[3] / 16, e, 3)
    assert positive_after_shift(-discriminants[4] / 4, e, 3)

    # Their moduli are < 4, while the two real roots of factor 1 have
    # modulus < 6.  Thus -5-2*sqrt(6) is the unique spectral-radius root.
    coefficients = [sp.Poly(factor, x).all_coeffs() for factor in factors]
    a1, b1, _ = coefficients[1]
    assert positive_after_shift(6 * a1 - b1, e, 3)
    for index in (2, 3, 4):
        ai, _, ci = coefficients[index]
        assert positive_after_shift(16 * ai - ci, e, 3)

    # A small exact diagnostic records the boundary of the spectral split:
    # the fixed quadratic defines a moving, pairwise transverse two-plane,
    # and neither the bare step nor a color dilation carries it to the plane
    # two modes later.
    steps = {mode: exact_step(constant_graph, upper_constant, mode) for mode in (4, 6)}
    bundles = {}
    for mode, step in steps.items():
        quadratic = step**2 + 10 * step + sp.eye(10)
        assert quadratic.rank() == 8
        bundles[mode] = sp.Matrix.hstack(*quadratic.nullspace())
    assert bundles[4].row_join(bundles[6]).rank() == 4
    dilation = diagonal_powers(sp.Rational(3, 2), UPPER_COL_J)
    transported = dilation * steps[6] * bundles[6]
    target_quadratic = steps[4] ** 2 + 10 * steps[4] + sp.eye(10)
    assert (target_quadratic * transported).rank() == 2

    # Bounded exact evidence for the next viable positivity target.  The
    # actual parameter coupling advances color by one and lowers mode by two.
    # Two such steps have a parameter-independent outer-product sign pattern.
    # This is deliberately not asserted as a symbolic all-parameter theorem.
    expected_left_signs = (-1, 1, 1, -1, 1, -1, 1, -1, -1, -1)
    expected_right_signs = (1, 1, 1, 1, 1, 1, 1, 1, 1, -1)
    for color, mode in ((2, 6), (2, 8), (3, 10)):
        two_step = color_mode_step(
            constant_graph, upper_constant, color + 1, mode - 2
        ) * color_mode_step(constant_graph, upper_constant, color, mode)
        assert sign_outer_product(two_step) == (
            expected_left_signs,
            expected_right_signs,
        )

    leading = [sp.Poly(factor, x).LC() for factor in factors]
    constant = [sp.Poly(factor, x).TC() for factor in factors]
    determinant_ratio = sp.factor(sp.prod(constant) / sp.prod(leading))
    print(
        {
            "pencil_factor_degrees": [sp.degree(factor, x) for factor in factors],
            "discriminants": discriminants,
            "det_M_e": determinant_ratio,
            "fixed_spectral_factor": factors[0],
            "fixed_bundle_intersection_e4_e6": 0,
            "color_transport_residual_rank": 2,
            "unique_spectral_radius_eigenvalue": "-5-2*sqrt(6)",
            "two_step_sample_left_signs": expected_left_signs,
            "two_step_sample_right_signs": expected_right_signs,
        }
    )


if __name__ == "__main__":
    raise SystemExit(
        "INVALIDATED: mode indices are shifted; rebuild from the raw local solve"
    )
