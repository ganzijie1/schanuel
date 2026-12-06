"""Regression tests for the FLINT-backed Bernstein certificate."""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        x,
        y,
    )
    from .check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from .derive_reciprocal_ferrers_lambda5_prefix18 import load_polynomial
    from .explore_reciprocal_ferrers_lambda3 import PAIRS
    from .fast_exact_bernstein import (
        affine_power_matrix,
        as_fmpq,
        certify_tensor_bernstein_sign,
        power_to_bernstein_matrix,
    )
except ImportError:
    from check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        x,
        y,
    )
    from check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from derive_reciprocal_ferrers_lambda5_prefix18 import load_polynomial
    from explore_reciprocal_ferrers_lambda3 import PAIRS
    from fast_exact_bernstein import (
        affine_power_matrix,
        as_fmpq,
        certify_tensor_bernstein_sign,
        power_to_bernstein_matrix,
    )


def small_regression() -> None:
    polynomial = sp.Poly(
        7 * x**4 * y**3 - 11 * x**3 * y + 5 * x * y**2 - 13,
        x,
        y,
        domain=sp.QQ,
    )
    old_coefficients, old_power = bernstein_coefficients(
        polynomial, X_INTERVAL, C_INTERVAL
    )
    power = affine_power_matrix(polynomial, X_INTERVAL, C_INTERVAL)
    for i in range(polynomial.degree(x) + 1):
        for j in range(polynomial.degree(y) + 1):
            assert power[i, j] == as_fmpq(old_power.nth(i, j))
    tx = power_to_bernstein_matrix(polynomial.degree(x))
    ty = power_to_bernstein_matrix(polynomial.degree(y))
    fast_coefficients = tx * power * ty.transpose()
    for i, row in enumerate(old_coefficients):
        for j, value in enumerate(row):
            assert fast_coefficients[i, j] == as_fmpq(value)
    print("small FLINT/reference coefficient regression: accepted", flush=True)


def prefix16_regression() -> None:
    determinant = load_polynomial("lambda5_prefix16", tuple(PAIRS[:16]))
    assert determinant is not None
    coefficient, factors = sp.factor_list(determinant.as_expr())
    assert coefficient == 587068342272
    mixed = [
        factor
        for factor, multiplicity in factors
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(mixed) == 1
    invariant = invariant_strip_polynomial(sp.Poly(mixed[0], x, y, domain=sp.QQ))
    certificate = certify_tensor_bernstein_sign(
        invariant, X_INTERVAL, C_INTERVAL, 1
    )
    print(certificate, flush=True)
    print("prefix 16 fast exact Bernstein regression: accepted", flush=True)


if __name__ == "__main__":
    small_regression()
    prefix16_regression()
