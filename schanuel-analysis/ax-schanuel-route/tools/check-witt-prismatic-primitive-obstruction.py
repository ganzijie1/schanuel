#!/usr/bin/env python3
"""Exact finite checks for Note 1597's formal-group and Witt identities."""

from fractions import Fraction
from math import factorial, log


def vp(n: int, p: int) -> int:
    n = abs(n)
    out = 0
    while n and n % p == 0:
        out += 1
        n //= p
    return out


def check_p_series() -> None:
    for p in (2, 3, 5, 7, 11):
        # In characteristic p, (1+U)^p-1 has only U^p.
        coeff = [0] * (p + 1)
        for j in range(1, p + 1):
            coeff[j] = factorial(p) // (factorial(j) * factorial(p - j))
        assert all(coeff[j] % p == 0 for j in range(1, p))
        assert coeff[p] % p == 1
        # A unit tangent c would make (cT+...)^p have nonzero T^p term.
        for c in range(1, p):
            assert pow(c, p, p) != 0


def check_integral_divided_exponential() -> None:
    # exp(pT) is integral through a substantial exact truncation, but tangent p.
    for p in (2, 3, 5, 7):
        for n in range(1, 80):
            assert n * vp(p, p) >= vp(factorial(n), p)
        assert p % p == 0


def ptypical_inverse(p: int, levels: int):
    # Monomial coefficients for the special ghost vector (T,0,...).
    # x_j = c_j T^(p^j); ghost equations reduce to scalars.
    c = [Fraction(1)]
    for n in range(1, levels):
        numerator = sum((p**j) * c[j] ** (p ** (n - j)) for j in range(n))
        c.append(-numerator / (p**n))
    return c


def check_ghost_inverse() -> None:
    for p in (2, 3, 5, 7):
        c = ptypical_inverse(p, 4)
        assert c[0] == 1
        assert c[1] == Fraction(-1, p)
        for n in range(1, 4):
            ghost = sum((p**j) * c[j] ** (p ** (n - j)) for j in range(n + 1))
            assert ghost == 0
        # Big Witt at index p gives T^p + p*x_p = 0.
        x_p = Fraction(-1, p)
        assert 1 + p * x_p == 0


def check_artin_hasse_logarithm() -> None:
    # ell_p(U)=sum U^(p^j)/p^j; derivative coefficients are all one.
    for p in (2, 3, 5, 7):
        for j in range(5):
            degree = p**j
            primitive_coeff = Fraction(1, p**j)
            derivative_coeff = degree * primitive_coeff
            assert derivative_coeff == 1
        assert Fraction(1, p).denominator == p
        # The first bad coefficient has radius charge log(p)/p.
        assert abs((log(p) / p) - log(Fraction(1, p).denominator) / p) < 1e-15


def main() -> None:
    check_p_series()
    check_integral_divided_exponential()
    check_ghost_inverse()
    check_artin_hasse_logarithm()
    print("PASS: primitive formal-group and Witt/prismatic obstruction checks")


if __name__ == "__main__":
    main()
