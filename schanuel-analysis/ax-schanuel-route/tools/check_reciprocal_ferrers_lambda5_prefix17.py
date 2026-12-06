"""Exact invariant-strip certificate for reciprocal Lambda_5 prefix 17."""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from .check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y
except ImportError:
    from check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from check_reciprocal_ferrers_lambda5_prefix16 import (
        C_INTERVAL,
        invariant_strip_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y


EXPECTED_COEFFICIENT = 70_448_201_072_640
EXPECTED_SMALL_FACTORS = ((y, 21), (x, 29))
EXPECTED_MIXED_DATA = (86, 2700)


def mixed_factor() -> sp.Poly:
    coefficient, factors = sp.factor_list(log_wronskian(17))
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


def main() -> None:
    factor = mixed_factor()
    invariant = invariant_strip_polynomial(factor)
    print(
        "Q17 data:",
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
        "prefix 17 invariant-strip certificate:",
        "factor sign +1, Wronskian sign +1,",
        f"boxes={stats.boxes}, depth={stats.max_depth},",
        f"exact minimum={stats.minimum_lower_bound}",
    )
    print("reciprocal Ferrers Lambda_5 prefix 17 certificate: accepted")


if __name__ == "__main__":
    main()
