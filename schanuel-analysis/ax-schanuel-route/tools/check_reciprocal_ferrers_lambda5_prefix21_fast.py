"""FLINT-backed exact narrow-strip certificate for prefix 21."""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda5_prefix16 import invariant_strip_polynomial
    from .check_reciprocal_ferrers_lambda5_prefix20_fast import (
        NARROW_C_INTERVAL,
        NARROW_X_INTERVAL,
    )
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from .fast_exact_bernstein import certify_tensor_bernstein_sign
except ImportError:
    from check_reciprocal_ferrers_lambda5_prefix16 import invariant_strip_polynomial
    from check_reciprocal_ferrers_lambda5_prefix20_fast import (
        NARROW_C_INTERVAL,
        NARROW_X_INTERVAL,
    )
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from fast_exact_bernstein import certify_tensor_bernstein_sign


EXPECTED_COEFFICIENT = 29_917_468_619_617_547_059_200
EXPECTED_SMALL_FACTORS = ((x, 35), (y, 35), (x + y, 3))
EXPECTED_MIXED_DATA = (137, 6805)


def mixed_factor() -> sp.Poly:
    pairs = tuple(PAIRS[:21])
    cached = load_polynomial("lambda5_prefix21_mixed", pairs)
    if cached is not None:
        assert (cached.total_degree(), len(cached.terms())) == EXPECTED_MIXED_DATA
        return sp.Poly(cached, x, y, domain=sp.QQ)
    determinant = load_polynomial("lambda5_prefix21_sylvester", pairs)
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
    save_polynomial("lambda5_prefix21_mixed", pairs, result)
    return result


def main() -> None:
    invariant = invariant_strip_polynomial(mixed_factor())
    assert (invariant.degree(x), invariant.degree(y)) == (274, 137)
    assert len(invariant.terms()) == 6805
    certificate = certify_tensor_bernstein_sign(
        invariant, NARROW_X_INTERVAL, NARROW_C_INTERVAL, 1
    )
    assert (certificate.rows, certificate.columns) == (275, 138)
    print("narrow intervals:", NARROW_X_INTERVAL, NARROW_C_INTERVAL, flush=True)
    print(certificate, flush=True)
    print(
        "reciprocal Ferrers Lambda_5 prefix 21 narrow exact certificate: accepted",
        flush=True,
    )


if __name__ == "__main__":
    main()
