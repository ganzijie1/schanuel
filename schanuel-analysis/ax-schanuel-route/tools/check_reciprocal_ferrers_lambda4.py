"""Exact Bernstein certificate for the reciprocal Lambda_4 Wronskians.

The column order extends the certified Lambda_3 order by

    (0,4), (1,3), (2,2), (3,1), (4,0).

For prefixes 11 through 15 the script recomputes the exact determinant,
checks its factor signature, converts the unique mixed factor to the tensor
Bernstein basis on the rational chamber rectangle, reverses that conversion
coefficientwise, and proves the required strict sign.  Certificate decisions
use rational arithmetic only.
"""

from __future__ import annotations

import sympy as sp

try:
    from .check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        Y_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from .explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y
except ImportError:
    from check_reciprocal_ferrers_lambda3 import (
        X_INTERVAL,
        Y_INTERVAL,
        bernstein_coefficients,
        bernstein_to_power,
        certify_sign,
    )
    from explore_reciprocal_ferrers_lambda3 import log_wronskian, x, y


TARGET_FACTOR_SIGNS = {11: -1, 12: -1, 13: 1, 14: 1, 15: 1}
TARGET_WRONSKIAN_SIGNS = {11: -1, 12: 1, 13: 1, 14: 1, 15: 1}
EXPECTED_SIGNATURES = {
    11: (110_592, ((x, 10), (y, 14))),
    12: (-663_552, ((x, 11), (y, 17))),
    13: (21_233_664, ((x, 13), (y, 19))),
    14: (254_803_968, ((x, 16), (y, 20), (x + y, 1))),
    15: (24_461_180_928, ((x, 20), (y, 20), (x + y, 3))),
}
EXPECTED_MIXED_DATA = {
    11: (31, 396),
    12: (38, 550),
    13: (46, 729),
    14: (54, 1053),
    15: (62, 1476),
}
COARSE_BERNSTEIN_LOWER_BOUNDS = {
    11: sp.Integer(10) ** 15,
    12: sp.Integer(10) ** 19,
    13: sp.Integer(10) ** 22,
    14: sp.Integer(10) ** 27,
    15: sp.Integer(1),
}


def factor_data(size: int) -> tuple[sp.Expr, int]:
    determinant = log_wronskian(size)
    coefficient, factors = sp.factor_list(determinant)
    expected_coefficient, expected_small = EXPECTED_SIGNATURES[size]
    assert coefficient == expected_coefficient

    small = tuple(
        (factor, multiplicity)
        for factor, multiplicity in factors
        if sp.Poly(factor, x, y).total_degree() <= 2
    )
    assert small == expected_small
    mixed = [
        factor
        for factor, multiplicity in factors
        if multiplicity == 1 and sp.Poly(factor, x, y).total_degree() > 2
    ]
    assert len(mixed) == 1
    polynomial = sp.Poly(mixed[0], x, y)
    assert (polynomial.total_degree(), len(polynomial.terms())) == EXPECTED_MIXED_DATA[size]

    sign = int(sp.sign(coefficient)) * TARGET_FACTOR_SIGNS[size]
    assert sign == TARGET_WRONSKIAN_SIGNS[size]
    return mixed[0], sign


def main() -> None:
    for size in range(11, 16):
        factor, wronskian_sign = factor_data(size)
        coefficients, transformed = bernstein_coefficients(
            factor, X_INTERVAL, Y_INTERVAL
        )
        assert bernstein_to_power(coefficients) == transformed.as_dict()
        stats = certify_sign(coefficients, TARGET_FACTOR_SIGNS[size])
        assert stats.minimum_lower_bound > COARSE_BERNSTEIN_LOWER_BOUNDS[size]
        print(
            f"prefix {size}: factor sign {TARGET_FACTOR_SIGNS[size]:+d}, "
            f"Wronskian sign {wronskian_sign:+d}, boxes={stats.boxes}, "
            f"depth={stats.max_depth}, "
            f"coarse Bernstein lower bound>"
            f"{COARSE_BERNSTEIN_LOWER_BOUNDS[size]}"
        )
    print("reciprocal Ferrers Lambda_4 exact Bernstein certificate: accepted")


if __name__ == "__main__":
    main()
