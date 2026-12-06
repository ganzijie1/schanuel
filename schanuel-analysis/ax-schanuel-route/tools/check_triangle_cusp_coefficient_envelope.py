"""Exact finite checks of Note 754's triangle coefficient envelope."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compute_triangle_cusp_cumulants_exact import determinant_polynomial  # noqa: E402


def check(degree: int, kappa: sp.Rational) -> None:
    polynomial, within, cross, _size = determinant_polynomial(degree, kappa)
    s = polynomial.gens[0]
    valuation = 2 * within
    leading = polynomial.coeff_monomial(s**valuation)
    assert leading != 0
    maximum_ratio = sp.Rational(0)
    maximum_index = 0
    for index in range(1, polynomial.degree() - valuation + 1):
        coefficient = abs(
            sp.Rational(polynomial.coeff_monomial(s ** (valuation + index)), leading)
        )
        assert coefficient <= cross**index
        assert coefficient * sp.factorial(index) <= cross**index
        if coefficient and coefficient ** sp.Rational(1, index) > maximum_ratio:
            maximum_ratio = coefficient ** sp.Rational(1, index)
            maximum_index = index
    assert maximum_index == 1
    assert maximum_ratio == cross
    print(
        f"d={degree} kappa={kappa} degree(Q)={polynomial.degree()-valuation} "
        f"max-root-coefficient=T={cross}"
    )


def main() -> None:
    for kappa in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)):
        for degree in range(2, 5):
            check(degree, kappa)
    for degree in range(2, 6):
        check(degree, sp.Rational(1))
    print("triangle cusp factorial coefficient envelope: accepted")


if __name__ == "__main__":
    main()
