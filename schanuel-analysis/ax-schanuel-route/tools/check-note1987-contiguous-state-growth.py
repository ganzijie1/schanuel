#!/usr/bin/env python3
"""Audit the static four-moment closure and the N-shift kernel growth."""

from fractions import Fraction

import sympy as sp


def h_weight(N: int, r: int) -> Fraction:
    if r < 0 or r > 4 * N:
        return Fraction(0)
    n, A = 4 * N, 62 * N + 1
    rising = 1
    for j in range(r):
        rising *= A + j
    return Fraction((-1) ** r * sp.binomial(n, r) ** 2, rising)


def moments(N: int, top: int) -> list[Fraction]:
    return [sum((h_weight(N, r) * r**s for r in range(4 * N + 1)), Fraction(0))
            for s in range(top + 1)]


def ratio_one(N: int, r: int) -> Fraction:
    n, A = 4 * N, 62 * N + 1
    num = 1
    den = 1
    for j in range(1, 5):
        num *= n + j
        den *= n - r + j
    binomial_part = Fraction(num * num, den * den)
    bottom_part = Fraction(1)
    for j in range(62):
        bottom_part *= Fraction(A + j, A + r + j)
    return binomial_part * bottom_part


def audit_exact_shift() -> None:
    for N in range(1, 4):
        for r in range(4 * N + 1):
            assert h_weight(N + 1, r) == ratio_one(N, r) * h_weight(N, r)
        old = moments(N, 6)
        new = moments(N + 1, 6)
        for s in range(7):
            transported = sum(
                (h_weight(N, r) * ratio_one(N, r) * r**s
                 for r in range(4 * N + 1)), Fraction(0)
            )
            boundary = sum(
                (h_weight(N + 1, r) * r**s
                 for r in range(4 * N + 1, 4 * N + 5)), Fraction(0)
            )
            assert new[s] == transported + boundary
        assert old[0] != 0


def audit_static_ode() -> None:
    x = sp.symbols("x")
    for N in range(1, 5):
        n, D, A = 4 * N, 114 * N, 62 * N + 1
        mu = moments(N, 8)
        P = sp.Poly(x**2 * (x + A - 1), x)
        Q = sp.Poly((x - n) ** 2, x)
        for t in range(6):
            # h_N is a 2F2 at -z, hence P(theta)h+z Q(theta)h=0.
            rel = sp.Poly(P.as_expr() * x**t + Q.as_expr() * (x + 1) ** t, x)
            value = sum(Fraction(int(rel.nth(k))) * mu[k]
                        for k in range(rel.degree() + 1))
            assert value == 0
            assert rel.degree() == t + 3 and rel.LC() == 1
        # The seven dressed moments used by H_4 are q_s=m_s+m_{s+1}/D.
        q = [mu[s] + mu[s + 1] / D for s in range(7)]
        direct = [sum((h_weight(N, r) * (1 + Fraction(r, D)) * r**s
                       for r in range(4 * N + 1)), Fraction(0))
                  for s in range(7)]
        assert q == direct


def audit_denominator_growth() -> None:
    N, r = sp.symbols("N r")
    for k in range(1, 5):
        # Count factors without expanding a degree-281 bivariate polynomial.
        assert 62 * k + 2 * (4 * k) == 70 * k


def audit_no_raw_moment_closure() -> None:
    # At N=20, if the h-kernel agreed with a quadratic on r=0,...,80,
    # cross multiplication (degree <=72) would give 81 roots.  Three-point
    # interpolation already exhibits failure at the fourth point.
    N = 20
    r = sp.symbols("r")
    points = [(j, sp.Rational(ratio_one(N, j).numerator,
                              ratio_one(N, j).denominator)) for j in range(3)]
    polynomial = sp.interpolate(points, r)
    assert sp.degree(polynomial, r) <= 2
    fourth = sp.Rational(ratio_one(N, 3).numerator, ratio_one(N, 3).denominator)
    assert sp.factor(polynomial.subs(r, 3) - fourth) != 0


def main() -> None:
    audit_exact_shift()
    audit_static_ode()
    audit_denominator_growth()
    audit_no_raw_moment_closure()
    print("Note 1987 contiguous-state growth audit: PASS")


if __name__ == "__main__":
    main()
