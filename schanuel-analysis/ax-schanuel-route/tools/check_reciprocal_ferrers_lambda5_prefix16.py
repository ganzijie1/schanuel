"""Exact invariant-strip certificate for the first Lambda_5 prefix.

The full (x,y) rectangle is too large: every possible first degree-five
column changes sign somewhere on it.  Along the reciprocal trajectory,
however, c=x*y=(log 2)*(log 3) is constant.  The rational logarithm bounds
place the trajectory inside

    69/100 <= x <= 21/25,
    7521/10000 <= c <= 77/100.

For the first degree-five column (4,1), this checker extracts the unique
mixed factor P_16 and certifies the sign of

    Q_16(x,c) = x^74 P_16(x,c/x).

All decisions are made with exact rational arithmetic.
"""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from .explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y
except ImportError:
    from check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y


C_INTERVAL = (sp.Rational(7521, 10000), sp.Rational(77, 100))
EXPECTED_COEFFICIENT = 587_068_342_272
EXPECTED_SMALL_FACTORS = ((y, 21), (x, 24), (x + y, 1))
EXPECTED_MIXED_DATA = (74, 2027)


def mixed_factor() -> sp.Poly:
    coefficient, factors = sp.factor_list(log_wronskian(16))
    assert coefficient == EXPECTED_COEFFICIENT
    small = tuple(
        (factor, multiplicity)
        for factor, multiplicity in factors
        if sp.Poly(factor, x, y).total_degree() <= 2
    )
    assert small == EXPECTED_SMALL_FACTORS
    mixed = [
        factor
        for factor, multiplicity in factors
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(mixed) == 1
    result = sp.Poly(mixed[0], x, y, domain=sp.QQ)
    assert (result.total_degree(), len(result.terms())) == EXPECTED_MIXED_DATA
    return result


def invariant_strip_polynomial(polynomial: sp.Poly) -> sp.Poly:
    clearing_power = polynomial.degree(y)
    coefficients: dict[tuple[int, int], sp.Rational] = {}
    for (x_power, y_power), coefficient in polynomial.as_dict().items():
        lifted_power = x_power - y_power + clearing_power
        assert lifted_power >= 0
        index = (lifted_power, y_power)
        coefficients[index] = coefficients.get(index, sp.Rational(0)) + coefficient
    return sp.Poly.from_dict(coefficients, (x, y), domain=sp.QQ)


def main() -> None:
    factor = mixed_factor()
    invariant = invariant_strip_polynomial(factor)
    print(
        "Q16 data:",
        f"bidegree=({invariant.degree(x)},{invariant.degree(y)})",
        f"terms={len(invariant.terms())}",
        flush=True,
    )
    coefficients, transformed = bernstein_coefficients(
        invariant, X_INTERVAL, C_INTERVAL
    )
    assert bernstein_to_power(coefficients) == transformed.as_dict()
    stats = certify_sign(coefficients, 1, depth_limit=24)
    print(
        "prefix 16 invariant-strip certificate:",
        "factor sign +1, Wronskian sign +1,",
        f"boxes={stats.boxes}, depth={stats.max_depth},",
        f"exact minimum={stats.minimum_lower_bound}",
    )
    print("reciprocal Ferrers Lambda_5 prefix 16 certificate: accepted")


if __name__ == "__main__":
    main()
