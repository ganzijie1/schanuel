"""Exact Bernstein certificates for corrected-kernel prefixes 11--15."""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import X_INTERVAL, Y_INTERVAL
    from .derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from .explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from .fast_exact_bernstein import certify_tensor_bernstein_sign
except ImportError:
    from check_reciprocal_ferrers_lambda3 import X_INTERVAL, Y_INTERVAL
    from derive_reciprocal_ferrers_lambda5_prefix18 import (
        load_polynomial,
        save_polynomial,
    )
    from explore_reciprocal_ferrers_lambda3 import PAIRS, x, y
    from fast_exact_bernstein import certify_tensor_bernstein_sign


EXPECTED = {
    11: (-36864, ((x, 12), (y, 12), (x - y, 3)), (28, 300), 1),
    12: (221184, ((x, 13), (y, 15), (x - y, 1)), (37, 477), -1),
    13: (21233664, ((y, 15), (x, 17)), (46, 742), 1),
    14: (254803968, ((y, 16), (x, 20), (x - y, 1)), (54, 1053), -1),
    15: (24461180928, ((x, 20), (y, 20), (x - y, 3)), (62, 1476), -1),
}


def mixed_factor(size: int) -> sp.Poly:
    coefficient_expected, small_expected, mixed_data, _sign = EXPECTED[size]
    pairs = tuple(PAIRS[:size])
    cache_name = f"corrected_prefix{size}_mixed"
    cached = load_polynomial(cache_name, pairs)
    if cached is not None:
        assert (cached.total_degree(), len(cached.terms())) == mixed_data
        return cached
    determinant = load_polynomial(f"corrected_prefix{size}", pairs)
    assert determinant is not None
    coefficient, factors = sp.factor_list(determinant.as_expr())
    assert coefficient == coefficient_expected
    small = tuple(
        (factor, multiplicity)
        for factor, multiplicity in factors
        if sp.Poly(factor, x, y).total_degree() <= 2
    )
    assert small == small_expected
    mixed = [
        factor
        for factor, multiplicity in factors
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(mixed) == 1
    result = sp.Poly(mixed[0], x, y, domain=sp.QQ)
    assert (result.total_degree(), len(result.terms())) == mixed_data
    save_polynomial(cache_name, pairs, result)
    return result


def main() -> None:
    for size in range(11, 16):
        target_sign = EXPECTED[size][3]
        factor = mixed_factor(size)
        certificate = certify_tensor_bernstein_sign(
            factor, X_INTERVAL, Y_INTERVAL, target_sign
        )
        print(
            f"corrected prefix {size}: factor sign {target_sign:+d}",
            certificate,
            flush=True,
        )
    print("corrected reciprocal Lambda_4 exact certificates: accepted", flush=True)


if __name__ == "__main__":
    main()
