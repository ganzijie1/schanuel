#!/usr/bin/env python3
"""Primitive-energy scan for Note 2303.  Pass --full for n<=6,d<=5."""

import sys
from fractions import Fraction
from math import comb, gcd

import mpmath as mp
import sympy as sp

z, c = sp.symbols("z c")
mp.mp.dps = 60
full = "--full" in sys.argv
max_n, max_degree = (6, 5) if full else (4, 2)


def one_moment(base, k):
    if k > 0:
        return Fraction(base**k-1, k*base**k)
    return Fraction(base**(-k)-1, -k)


def rational_moment(k):
    if k == 0:
        return c
    value = one_moment(2, k)*one_moment(3, k)
    return sp.Rational(value.numerator, value.denominator)


def real_moment(k):
    if k == 0:
        return mp.log(2)*mp.log(3)
    value = one_moment(2, k)*one_moment(3, k)
    return mp.mpf(value.numerator)/value.denominator


def audit(name, coefficients, n):
    matrix = sp.Matrix([
        [sum(a*rational_moment(i-j+k)
             for k, a in enumerate(coefficients))
         for j in range(n)] for i in range(n)
    ])
    polynomial = sp.Poly(sp.expand(matrix.det()), c)
    common_denominator = sp.ilcm(*[
        int(sp.denom(a)) for a in polynomial.all_coeffs()
    ])
    content = 0
    for a in polynomial.all_coeffs():
        content = gcd(content, abs(int(a*common_denominator)))
    real_matrix = mp.matrix([
        [sum((mp.mpf(a.p)/a.q)*real_moment(i-j+k)
             for k, a in enumerate(coefficients))
         for j in range(n)] for i in range(n)
    ])
    determinant = mp.det(real_matrix)
    arch = mp.log(abs(determinant))/(n*n)
    arithmetic = mp.log(mp.mpf(common_denominator)/content)/(n*n)
    print(name, "n=", n, "net=", mp.nstr(arch+arithmetic, 12),
          "arch=", mp.nstr(arch, 12),
          "arith=", mp.nstr(arithmetic, 12))


for n in range(2, max_n+1):
    audit("unfiltered", [sp.Rational(1)], n)
    for degree in range(1, max_degree+1):
        Q = sp.cancel(
            sp.chebyshevt(degree, (12*z-7)/5)
            / sp.chebyshevt(degree, sp.Rational(-7, 5))
        )
        R = sp.Poly(sp.expand(Q**2), z)
        coefficients = [sp.Rational(0)]*(R.degree()+1)
        for (k,), a in R.terms():
            coefficients[k] = a
        audit(f"chebyshev-square-{degree}", coefficients, n)

