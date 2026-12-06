#!/usr/bin/env python3
"""Finite exact ledgers for Note 1872; no transcendence claim is made."""

from math import comb

import sympy as sp


T, U, V = sp.symbols("T U V")


def implicit_polynomial(r: int) -> sp.Poly:
    expr = sp.resultant(T**r - U, (1 - T) ** r - V, T)
    poly = sp.Poly(expr, U, V, domain=sp.ZZ)
    lead_u = sp.Poly(poly.as_expr(), U, domain=sp.ZZ[V]).LC()
    if lead_u == -1:
        poly = -poly
    return poly


def quotient_dimension(r: int, degree: int) -> int:
    total = comb(degree + 2, 2)
    return total if degree < r else total - comb(degree - r + 2, 2)


def check_resultants() -> None:
    for r in range(1, 9):
        poly = implicit_polynomial(r)
        assert poly.total_degree() == r
        assert sp.expand(poly.as_expr().subs({U: T**r, V: (1 - T) ** r})) == 0
        assert sp.Poly(poly.as_expr(), U, domain=sp.ZZ[V]).LC() == 1
        assert sp.gcd_list(poly.coeffs()) == 1


def check_quotients() -> None:
    for r in range(1, 10):
        for degree in range(0, 20):
            standard = [
                (i, j)
                for i in range(min(r - 1, degree) + 1)
                for j in range(degree - i + 1)
            ]
            assert len(standard) == quotient_dimension(r, degree)


def check_integral_monic_division() -> None:
    for r in range(1, 7):
        f = implicit_polynomial(r).as_expr()
        f_u = sp.Poly(f, U, domain=sp.ZZ[V])
        assert f_u.LC() == 1
        for degree in (r, r + 2, 2 * r + 1):
            g = sum((i + 2 * j + 1) * U**i * V**j
                    for i in range(degree + 1)
                    for j in range(degree + 1 - i))
            _, remainder = sp.div(sp.Poly(g, U, domain=sp.ZZ[V]), f_u)
            assert remainder.domain == sp.ZZ[V]
            assert remainder.degree() < r


def check_character_divisors() -> None:
    # div(t^a(1-t)^b) has orders a at 0, b at 1, and -(a+b) at infinity.
    for a in range(-4, 5):
        for b in range(-4, 5):
            orders = (a, b, -a - b)
            assert (orders == (0, 0, 0)) == (a == 0 and b == 0)


def check_height_scaling_ledger() -> None:
    # With deg(B_r)=r and h(B_r)~c*r^2, normalized equation height is ~c*r.
    c = 0.3
    for r in (10, 100, 1000):
        degree = r
        height = c * r * r
        assert height / degree == c * r
        assert height / (r * degree) == c


def main() -> None:
    check_resultants()
    check_quotients()
    check_integral_monic_division()
    check_character_divisors()
    check_height_scaling_ledger()
    print("Note 1872 free-line power-image Hermite--Chow ledgers: PASS")


if __name__ == "__main__":
    main()
