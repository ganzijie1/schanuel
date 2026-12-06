"""Regression tests for the FLINT covariant Sylvester backend."""

from __future__ import annotations

import sympy as sp

try:
    from .fast_covariant_sylvester import sylvester_quotient, to_flint, to_sympy
    from .explore_reciprocal_ferrers_lambda3 import x, y
except ImportError:
    from fast_covariant_sylvester import sylvester_quotient, to_flint, to_sympy
    from explore_reciprocal_ferrers_lambda3 import x, y


def main() -> None:
    sample = sp.Poly(7 * x**4 * y - 3 * x * y**2 + 11, x, y, domain=sp.ZZ)
    assert to_sympy(to_flint(sample)) == sample

    a = sp.Poly(x + y, x, y, domain=sp.ZZ)
    b = a * sp.Poly(x**2 + y, x, y, domain=sp.ZZ)
    c = a * sp.Poly(x + y**2, x, y, domain=sp.ZZ)
    correction = sp.Poly(2 * x - 3 * y, x, y, domain=sp.ZZ)
    delta = lambda p: sp.Poly(x * sp.diff(p.as_expr(), x) - y * sp.diff(p.as_expr(), y), x, y)
    numerator = b * delta(c) - c * delta(b) + correction * b * c
    expected, remainder = sp.div(numerator, a, domain=sp.ZZ)
    assert remainder.is_zero
    actual = sylvester_quotient(a, b, c, 2, -3)
    assert actual == expected
    print("fast covariant Sylvester regression: accepted")


if __name__ == "__main__":
    main()
