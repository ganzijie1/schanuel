"""Reference exact narrow-tube certificate for the derived prefix 20."""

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
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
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
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y


EXPECTED_COEFFICIENT = 311_640_298_121_016_115_200
EXPECTED_SMALL_FACTORS = ((y, 32), (x, 33), (x + y, 1))
EXPECTED_MIXED_DATA = (124, 5715)
LOG2_INTERVAL = (
    sp.Rational(693147180, 10**9),
    sp.Rational(693147181, 10**9),
)
LOG3_INTERVAL = (
    sp.Rational(1098612288, 10**9),
    sp.Rational(1098612289, 10**9),
)
NARROW_X_INTERVAL = (
    LOG2_INTERVAL[0],
    sp.Rational(6, 5) * LOG2_INTERVAL[1],
)
NARROW_C_INTERVAL = (
    LOG2_INTERVAL[0] * LOG3_INTERVAL[0],
    LOG2_INTERVAL[1] * LOG3_INTERVAL[1],
)


def mixed_factor() -> sp.Poly:
    pairs = tuple(PAIRS[:20])
    cached = load_polynomial("lambda5_prefix20_mixed", pairs)
    if cached is not None:
        assert (cached.total_degree(), len(cached.terms())) == EXPECTED_MIXED_DATA
        return sp.Poly(cached, x, y, domain=sp.QQ)
    determinant = load_polynomial("lambda5_prefix20_sylvester", pairs)
    assert determinant is not None
    coefficient, factors = sp.factor_list(determinant.as_expr())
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
    save_polynomial("lambda5_prefix20_mixed", pairs, result)
    return result


def main() -> None:
    factor = mixed_factor()
    invariant = invariant_strip_polynomial(factor)
    assert (invariant.degree(x), invariant.degree(y)) == (248, 124)
    assert len(invariant.terms()) == 5715
    print(
        "Q20 data:",
        f"bidegree=({invariant.degree(x)},{invariant.degree(y)})",
        f"terms={len(invariant.terms())}",
        flush=True,
    )
    coefficients, transformed = bernstein_coefficients(
        invariant, NARROW_X_INTERVAL, NARROW_C_INTERVAL
    )
    assert bernstein_to_power(coefficients) == transformed.as_dict()
    stats = certify_sign(coefficients, 1, depth_limit=24)
    print(
        "prefix 20 narrow-tube certificate:",
        "factor sign +1, Wronskian sign +1,",
        f"boxes={stats.boxes}, depth={stats.max_depth},",
        f"exact minimum={stats.minimum_lower_bound}",
    )
    print("reciprocal Ferrers Lambda_5 prefix 20 certificate: accepted")


if __name__ == "__main__":
    main()
