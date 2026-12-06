#!/usr/bin/env python3
"""Exact checks and reconnaissance for the positive bordered e+pi Gram packet."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm

import mpmath as mp
import sympy as sp
from flint import fmpq, fmpq_mat

x = sp.symbols("x")
S = sp.symbols("S")

anchor = x * (x**4 - x**3 + 2*x**2 - 2*x + 1)
ideal_generator = x * (x - 1) * (1 + x**2) ** 2


def integral_poly(poly: sp.Poly) -> Fraction:
    answer = Fraction(0)
    for (degree,), coefficient in poly.terms():
        coefficient = sp.Rational(coefficient)
        answer += Fraction(int(coefficient.p), int(coefficient.q) * (degree + 1))
    return answer


def rational_part(q, r) -> Fraction:
    product = sp.expand(q * r)
    endpoint = sp.expand(product).subs(x, 1)
    numerator = sp.expand(sp.diff(product, x) + product - endpoint)
    quotient, remainder = sp.div(numerator, 1 + x**2, domain=sp.QQ)
    assert sp.expand(remainder) == 0
    assert product.subs(x, 0) == 0
    return 4 * integral_poly(sp.Poly(quotient, x, domain=sp.QQ))


def to_fmpq(value: Fraction):
    return fmpq(value.numerator, value.denominator)


def primitive_linear_form(n: int, a: int, b: int):
    basis = [anchor]
    basis.extend(
        sp.expand(ideal_generator * x ** (a + j) * (1 - x) ** b)
        for j in range(n - 1)
    )
    rational = [[rational_part(q, r) for r in basis] for q in basis]
    matrix0 = fmpq_mat([[to_fmpq(value) for value in row] for row in rational])
    beta = matrix0.det()
    cofactor = fmpq_mat(
        [[to_fmpq(rational[i][j]) for j in range(1, n)]
         for i in range(1, n)]
    ).det() if n > 1 else fmpq(1)
    A = Fraction(int(cofactor.p), int(cofactor.q))
    B = Fraction(int(beta.p), int(beta.q))
    denominator = lcm(A.denominator, B.denominator)
    ai = A.numerator * (denominator // A.denominator)
    bi = B.numerator * (denominator // B.denominator)
    content = gcd(abs(ai), abs(bi))
    ai //= content
    bi //= content
    if ai < 0:
        ai, bi = -ai, -bi
    return ai, bi, denominator, content, basis, rational


def structural_checks() -> None:
    assert anchor.subs(x, 0) == 0 and anchor.subs(x, 1) == 1
    for z in (sp.I, -sp.I):
        assert sp.simplify(anchor.subs(x, z) - 1) == 0
        assert sp.simplify(sp.diff(anchor, x).subs(x, z)) == 0

    q, r = sp.symbols("q r")  # marker that all checks below are polynomial
    rho = 4 * (1 + x) ** 2 / (1 + x**2) ** 2
    collapsed = sp.cancel(ideal_generator**2 * rho)
    assert sp.expand(collapsed - 4 * x**2 * (1 - x**4) ** 2) == 0
    cross = sp.cancel(ideal_generator * rho)
    assert sp.denom(cross) == 1

    # Exhaust the defining linear conditions through degree nine and verify
    # that their zero-endpoint kernel is exactly the principal ideal.
    for degree in range(6, 10):
        rows = []
        for functional in range(6):
            row = []
            for j in range(degree + 1):
                monomial = x**j
                rem0 = sp.Poly(monomial, x).rem(sp.Poly(x**2 + 1, x))
                rem1 = sp.Poly(sp.diff(monomial, x), x).rem(sp.Poly(x**2 + 1, x))
                values = (monomial.subs(x, 0), monomial.subs(x, 1),
                          rem0.nth(0), rem0.nth(1), rem1.nth(0), rem1.nth(1))
                row.append(values[functional])
            rows.append(row)
        matrix = sp.Matrix(rows)
        assert matrix.rank() == 6
        assert degree + 1 - matrix.rank() == degree - 5
        for j in range(degree - 5):
            candidate = sp.expand(ideal_generator * x**j)
            vector = sp.Matrix([sp.Poly(candidate, x).nth(k)
                                for k in range(degree + 1)])
            assert matrix * vector == sp.zeros(6, 1)


def main() -> None:
    structural_checks()
    mp.mp.dps = 100
    print("PASS structural anchor, product admissibility, positivity weight, and ideal kernel")
    ratios = ((0, 0), (1, 0), (0, 1), (1, 1), (1, 2), (2, 1))
    for n in range(2, 13):
        records = []
        for ra, rb in ratios:
            a = (ra * n) // 2
            b = (rb * n) // 2
            ai, bi, denominator, content, _, _ = primitive_linear_form(n, a, b)
            value = mp.mpf(ai) * (mp.e + mp.pi) + mp.mpf(bi)
            records.append((float(mp.log(abs(value)) / (n * n)), a, b,
                            ai, bi, denominator, content))
        best = min(records)
        print("n=%d energy=%.15f a=%d b=%d A=%d B=%d den=%d cont=%d" %
              ((n,) + best))


if __name__ == "__main__":
    main()
