"""Exact pointwise infinity data for the T2 kernel diagonal blocks.

This computes algebraic Laurent roots of the four quadratic diagonal blocks
of the exact 2+2+2+2 constant flag.  These are pointwise characteristic
roots, not BT exponential roots: a nonautonomous moving gauge uses different
bases at e and e-2.  The companion six-channel audit performs that correction.
"""

from __future__ import annotations

import sympy as sp

from t2_corrected_mode_spectral import expected_factors
from t2_kernel_invariant_flag import constant_flag_basis
from t2_weighted_kernel_block import polynomial_kernel_solution


def root_series(factor, x, e, t, order=3):
    a, b, c = sp.Poly(factor, x).all_coeffs()
    discriminant = sp.factor(b**2 - 4*a*c)
    roots = [sp.cancel((-b + sign*sp.sqrt(discriminant))/(2*a))
             for sign in (1, -1)]
    return discriminant, [
        sp.series(root.subs(e, 1/t), t, 0, order).removeO().expand()
        for root in roots
    ]


def main():
    e, x, t = sp.symbols("e x t")
    factors = expected_factors(x, e)[1:]
    formal = []
    for index, factor in enumerate(factors, 1):
        discriminant, roots = root_series(factor, x, e, t)
        formal.append({
            "factor": index,
            "discriminant": discriminant,
            "roots_through_inverse_square": roots,
        })

    expected_near_coefficients = (
        (3 + sp.sqrt(3)*sp.I, 3 - sp.sqrt(3)*sp.I),
        (sp.Rational(3, 2) + sp.sqrt(15)*sp.I/2,
         sp.Rational(3, 2) - sp.sqrt(15)*sp.I/2),
        (sp.Rational(5, 2) + sp.sqrt(7)*sp.I/2,
         sp.Rational(5, 2) - sp.sqrt(7)*sp.I/2),
    )
    for item, coefficients in zip(formal[:3], expected_near_coefficients):
        for root, coefficient in zip(item["roots_through_inverse_square"], coefficients):
            assert sp.expand(root.coeff(t, 0) - 1) == 0
            assert sp.expand(root.coeff(t, 1) - coefficient) == 0

    contracting = -2 + sp.sqrt(3)
    expanding = -2 - sp.sqrt(3)
    hyper_roots = formal[3]["roots_through_inverse_square"]
    assert sp.expand(hyper_roots[0].coeff(t, 0) - contracting) == 0
    assert sp.expand(hyper_roots[1].coeff(t, 0) - expanding) == 0
    assert sp.expand(hyper_roots[0].coeff(t, 1) - contracting) == 0
    assert sp.expand(hyper_roots[1].coeff(t, 1) - expanding) == 0

    # Calibrate that all three exact extensions into the hyperbolic block are
    # nonzero rank one.  Hence the six equal-exponential cross channels are
    # genuinely coupled before a Sylvester splitting is found.
    variable, _, _, numerator, denominator = polynomial_kernel_solution()
    basis = constant_flag_basis()
    transformed = (basis.inv() * numerator * basis / denominator).applyfunc(
        sp.factor
    )
    extension_ranks = tuple(
        transformed[:2, 2*i:2*i+2].rank() for i in range(1, 4)
    )
    assert extension_ranks == (1, 1, 1)

    B = sp.symbols("B", integer=True, positive=True)
    print({
        "pointwise_diagonal_root_series": formal,
        "pointwise_hyperbolic_expanding_root": expanding,
        "pointwise_hyperbolic_relative_inverse_e_coefficient": 1,
        "pointwise_largest_cross_channel":
            "pointwise expanding hyperbolic root wedge one near-unit root",
        "pointwise_cross_channel_dimension_over_C": 6,
        "extension_ranks_into_hyperbolic_block": extension_ranks,
        "odd_regular_step_count": (B - 3) / 2,
        "even_regular_step_count": (B - 4) / 2,
        "pointwise_root_power_not_BT_scale_odd": expanding ** ((B - 3) / 2),
        "pointwise_root_power_not_BT_scale_even": expanding ** ((B - 4) / 2),
        "corrected_moving_gauge_audit": "t2_six_channel_amplitude_audit.py",
        "BT_exponential_scale_claim": False,
        "scalar_leading_coefficient_proved_nonzero": False,
        "missing_for_actual_scalar_asymptotic": (
            "construct a joint mode-colour frame or a larger exterior "
            "difference module controlling the bidirectional colour leakage, "
            "then prove its endpoint leading amplitude does not cancel"
        ),
    })


if __name__ == "__main__":
    main()
