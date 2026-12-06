#!/usr/bin/env python3
"""Exact ledgers for Note 1890's mixed e+pi moment representation."""

from math import factorial

import sympy as sp


x = sp.symbols("x")


def endpoint_functional(polynomial: sp.Expr) -> sp.Expr:
    degree = sp.degree(polynomial, x)
    return sp.expand(sum((-1)**j * sp.diff(polynomial, x, j).subs(x, 1)
                         for j in range(degree + 1)))


def derangement(m: int) -> int:
    return int(sp.subfactorial(m))


def nu_moment(m: int) -> sp.Expr:
    # x=1-y and integral_0^infinity (1-y)^m exp(-y)dy.
    return sp.expand(sum(sp.binomial(m, j) * (-1)**j * factorial(j)
                         for j in range(m + 1)))


def nu_hankel(n: int) -> sp.Matrix:
    return sp.Matrix(n, n, lambda i, j: nu_moment(i+j))


def check_endpoint_measure() -> None:
    for m in range(13):
        expected = (-1)**m * derangement(m)
        assert endpoint_functional(x**m) == expected
        assert nu_moment(m) == expected
    samples = [1+2*x-3*x**4, x**7-5*x**3+9, (x-2)**8]
    for polynomial in samples:
        by_moments = sum(sp.Poly(polynomial, x).nth(m)*nu_moment(m)
                         for m in range(sp.degree(polynomial, x)+1))
        assert sp.expand(by_moments) == endpoint_functional(polynomial)


def check_laguerre_hankel() -> None:
    for n in range(1, 10):
        determinant = nu_hankel(n).det(method="domain-ge")
        expected = sp.prod(factorial(j)**2 for j in range(n))
        assert determinant == expected
        assert nu_hankel(n).rank() == n


def check_basis_invariance() -> None:
    for n in range(1, 8):
        hankel = nu_hankel(n)
        lower = sp.eye(n)
        upper = sp.eye(n)
        for i in range(n):
            for j in range(i):
                lower[i, j] = 2*i-3*j+1
                upper[i, j] = -i-2*j-1
        transformed = lower*hankel*upper.T
        assert lower.det() == upper.det() == 1
        assert transformed.det(method="domain-ge") == hankel.det(method="domain-ge")


def check_andreief_two_by_two() -> None:
    m0, m1, m2 = sp.symbols("m0 m1 m2")
    matrix = sp.Matrix([[m0, m1], [m1, m2]])
    determinant = matrix.det()
    # One half of the double integral of (y-x)^2.
    andreief = sp.expand((2*m0*m2-2*m1*m1)/2)
    assert determinant == andreief


def check_rank_two_obstruction() -> None:
    first = nu_hankel(2)
    assert first == sp.eye(2)
    for n in range(1, 9):
        assert nu_hankel(n).det() != 0


def check_factorial_growth_ledger() -> None:
    products = []
    for n in range(1, 30):
        product = sp.prod(factorial(j)**2 for j in range(n))
        products.append(product)
        if n > 1:
            assert product >= products[-2]
        if n > 2:
            assert product > products[-2]
    for n in range(1, 10):
        denominator = sp.prod(factorial(j)**2 for j in range(n))
        assert sp.Rational(nu_hankel(n).det(), denominator) == 1


def main() -> None:
    check_endpoint_measure()
    check_laguerre_hankel()
    check_basis_invariance()
    check_andreief_two_by_two()
    check_rank_two_obstruction()
    check_factorial_growth_ledger()
    print("Note 1890 mixed e+pi Andreief/Laguerre ledgers: PASS")


if __name__ == "__main__":
    main()
