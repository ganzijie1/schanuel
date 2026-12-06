#!/usr/bin/env python3
"""Check the delta support and the upper-Hermite dilation identity."""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import cache
from math import comb, factorial

import sympy as sp


def stirling2(n: int, k: int) -> int:
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k+1)) // factorial(k)


@cache
def coefficient(kind, d: int, k: int) -> Fraction:
    """Return [t^k w^d] g_(a,r,v)."""
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r + 1):
        for ell in range(v, k + 1):
            beta = k - r - alpha - ell
            if beta < 0 or d != a + r + alpha + beta + 2*ell:
                continue
            if a == 0 and beta:
                continue
            negbin = (1 if beta == 0 else
                      (-1)**beta * comb(a + beta - 1, beta))
            answer += Fraction(
                comb(r, alpha) * 2**(r-alpha) * negbin
                * factorial(v) * stirling2(ell, v), factorial(ell)
            )
    return answer


@cache
def hermite_dilation(j: int, v: int, lam: sp.Rational) -> sp.Rational:
    if j < v:
        return sp.Rational(0)
    z = sp.symbols("z")
    series = sp.series(((1+z)**lam - 1)**v, z, 0, j+1).removeO()
    return sp.expand(series).coeff(z, j)


def audit(maximum_s: int, lam: sp.Rational) -> None:
    # Infinitesimal coefficient formula.
    tau, z = sp.symbols("tau z")
    for v in range(1, maximum_s + 2):
        deriv = v*z**(v-1)*(1+z)*sp.log(1+z)
        for j in range(v, v + maximum_s + 3):
            actual = sp.expand(sp.series(deriv, z, 0, j+1).removeO()).coeff(z, j)
            expected = (sp.Integer(v) if j == v else
                        sp.Rational(v*(-1)**(j-v+1),
                                    (j-v+1)*(j-v)))
            assert actual == expected

    for s in range(1, maximum_s + 1):
        D = 2*s + 1
        for a in range(D + 1):
            for r in range(a + 1):
                vmax = (D-a-r)//2
                if vmax < 0:
                    continue
                for v in range(vmax + 1):
                    for u in range(0, min(4, s*s + 3*s + 1)):
                        for k in range(0, 2*s + 5):
                            for d in range(0, D + 2*s + 5):
                                base = coefficient((a, r, v), d, k)
                                if base:
                                    # Every nonzero aggregate coefficient
                                    # obeys the same delta support inequality.
                                    delta = d - (u+k)
                                    assert delta >= a + v - u

                                left = sp.Rational(base.numerator, base.denominator) * lam**(d-u-k)
                                # For fixed (d,k), virtual j above floor((d-a-r)/2)
                                # cannot contribute, so this finite sum is exact.
                                jmax = max(v, (d-a-r)//2)
                                right = sp.Rational(0)
                                for j in range(v, jmax + 1):
                                    cjv = hermite_dilation(j, v, lam)
                                    val = coefficient((a, r, j), d, k)
                                    right += (lam**(a-u) * cjv
                                              * sp.Rational(val.numerator, val.denominator))
                                assert sp.simplify(left-right) == 0

                                # Honest truncation has no residue at d<=D.
                                if d <= D:
                                    tail = sp.Rational(0)
                                    for j in range(max(v, vmax+1), jmax+1):
                                        val = coefficient((a, r, j), d, k)
                                        tail += (lam**(a-u)
                                                 * hermite_dilation(j, v, lam)
                                                 * sp.Rational(val.numerator, val.denominator))
                                    assert tail == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-s", type=int, default=4)
    parser.add_argument("--lambda-value", default="3/2")
    args = parser.parse_args()
    lam = sp.Rational(args.lambda_value)
    audit(args.maximum_s, lam)
    print("PASS: delta support and Hermite dilation identities hold")
