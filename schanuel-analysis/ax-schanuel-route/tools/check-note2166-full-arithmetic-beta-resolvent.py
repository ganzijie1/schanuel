#!/usr/bin/env python3
"""Exact checks for the full-arithmetic optimal beta-resolvent kernel."""

from __future__ import annotations

from math import gcd, log, sqrt

import sympy as sp

u = sp.symbols("u")


def lcm_upto(n: int) -> int:
    answer = 1
    for j in range(1, n + 1):
        answer = answer * j // gcd(answer, j)
    return answer


def linear_form(a: int, b: int, c: int, n: int):
    numerator = sp.expand((u - 1) ** (a * n) * (2 - u) ** (b * n))
    terms = {}
    for (degree,), coefficient in sp.Poly(numerator, u).terms():
        terms[degree - c * n - 1] = sp.Integer(coefficient)
    A = terms.get(-1, 0)
    B = sp.Rational(0)
    for exponent, coefficient in terms.items():
        if exponent == -1:
            continue
        B += coefficient * sp.Rational(2 ** (exponent + 1) - 1,
                                       exponent + 1)
    return sp.Integer(A), sp.factor(B)


# The symmetric optimum needs only D_n; the endpoint powers of two cancel.
for n in range(1, 9):
    A, B = linear_form(1, 1, 1, n)
    D = lcm_upto(n)
    assert A.is_Integer
    assert (D * B).is_Integer

# The formerly proposed 7:5:6 packet demonstrates the missing fixed-prime
# charge: D_(6n) alone can fail, while 2^n D_(6n) always clears it.
failed_without_two = False
for n in range(1, 5):
    _, B = linear_form(7, 5, 6, n)
    D = lcm_upto(6 * n)
    failed_without_two |= not (D * B).is_Integer
    assert (2**n * D * B).is_Integer
assert failed_without_two

t = sp.symbols("t", positive=True)
phi = t * (1 - t) / (1 + t)
t0 = sp.sqrt(2) - 1
assert sp.simplify(sp.diff(phi, t).subs(t, t0)) == 0
assert sp.simplify(phi.subs(t, t0) - (sp.sqrt(2) - 1) ** 2) == 0

efficiency = 2 * log(1 + sqrt(2))
assert efficiency < 2
quadratic_extra_recovery = 1 - efficiency / 2
assert 0.118 < quadratic_extra_recovery < 0.119

print("PASS: Note 2166 full denominator, symmetric saddle, and optimum")
print("optimal efficiency =", efficiency)
print("quadratic extra recovery threshold =", quadratic_extra_recovery)
