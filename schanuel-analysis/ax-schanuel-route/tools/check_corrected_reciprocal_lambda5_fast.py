"""Exact Bernstein certificates for corrected-kernel prefixes 16--21.

The target sign of each large mixed factor is read at the rational midpoint
of the certification rectangle.  The midpoint evaluation is exact; the
Bernstein transform then proves that this sign persists on the whole box.
"""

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
    16: (587068342272, {x: 22, y: 23, x - y: 1}, (74, 1942), -1, 1),
    17: (-14089640214528, {x: 25, y: 25, x - y: 3}, (83, 2349), 1, 1),
    18: (-1352605460594688, {x: 26, y: 29, x - y: 1}, (97, 3162), 1, 1),
    19: (-649250621085450240, {x: 31, y: 29}, (111, 4158), -1, 1),
    20: (-62328059624203223040, {x: 35, y: 30, x - y: 1}, (124, 5371), 1, 1),
    21: (
        -29917468619617547059200,
        {x: 35, y: 35, x - y: 3},
        (137, 6805),
        1,
        1,
    ),
}


def sign_at_midpoint(polynomial: sp.Poly) -> int:
    x_midpoint = sum(X_INTERVAL) / 2
    y_midpoint = sum(Y_INTERVAL) / 2
    value = polynomial.eval({x: x_midpoint, y: y_midpoint})
    assert value != 0
    return 1 if value > 0 else -1


def factors(size: int) -> tuple[sp.Integer, tuple[tuple[sp.Expr, int], ...], sp.Poly]:
    pairs = tuple(PAIRS[:size])
    determinant = load_polynomial(f"corrected_prefix{size}", pairs)
    assert determinant is not None
    coefficient, factor_list = sp.factor_list(determinant.as_expr())
    small = tuple(
        (sp.expand(factor), multiplicity)
        for factor, multiplicity in factor_list
        if sp.Poly(factor, x, y).total_degree() <= 2
    )
    assert all(factor in (x, y, x - y) for factor, _multiplicity in small)
    mixed_factors = [
        factor
        for factor, multiplicity in factor_list
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(mixed_factors) == 1
    mixed = sp.Poly(mixed_factors[0], x, y, domain=sp.QQ)
    save_polynomial(f"corrected_prefix{size}_mixed", pairs, mixed)
    return coefficient, small, mixed


def determinant_sign(
    coefficient: sp.Integer,
    small: tuple[tuple[sp.Expr, int], ...],
    mixed_sign: int,
) -> int:
    sign = 1 if coefficient > 0 else -1
    for factor, multiplicity in small:
        factor_sign = -1 if factor == x - y else 1
        sign *= factor_sign**multiplicity
    return int(sign * mixed_sign)


def main() -> None:
    for size in range(16, 22):
        coefficient, small, mixed = factors(size)
        expected_coefficient, expected_small, expected_data, expected_mixed_sign, expected_wronskian_sign = EXPECTED[size]
        assert coefficient == expected_coefficient
        assert dict(small) == expected_small
        assert (mixed.total_degree(), len(mixed.terms())) == expected_data
        target_sign = sign_at_midpoint(mixed)
        assert target_sign == expected_mixed_sign
        certificate = certify_tensor_bernstein_sign(
            mixed, X_INTERVAL, Y_INTERVAL, target_sign
        )
        wronskian_sign = determinant_sign(coefficient, small, target_sign)
        assert wronskian_sign == expected_wronskian_sign
        print(
            f"corrected prefix {size}: coefficient={coefficient} small={small} "
            f"mixed_degree={mixed.total_degree()} mixed_terms={len(mixed.terms())} "
            f"mixed_sign={target_sign:+d} wronskian_sign={wronskian_sign:+d} "
            f"certificate={certificate}",
            flush=True,
        )
    print("corrected reciprocal Lambda_5 exact certificates: accepted", flush=True)


if __name__ == "__main__":
    main()
