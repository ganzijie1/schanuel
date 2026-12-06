#!/usr/bin/env python3
"""Checks for Note 2213's sublinear Cayley operator ledger."""

from math import gcd, lcm, log

import sympy as sp


E = sp.symbols("E")


def odd_lcm(N):
    value = 1
    for k in range(N):
        value = lcm(value, 2*k + 1)
    return value


def cayley_polynomial(N):
    L = odd_lcm(N)
    return sp.Poly(sp.expand(2*sum(
        (L//(2*k + 1))*(E - 1)**(2*k + 1)*(E + 1)**(2*N - 2*k - 2)
        for k in range(N))), E, domain=sp.ZZ)


for N in range(1, 10):
    polynomial = cayley_polynomial(N)
    norm = sum(abs(int(coefficient)) for coefficient in polynomial.all_coeffs())
    bound = 2*N*odd_lcm(N)*2**(2*N - 1)
    assert norm <= bound, (N, norm, bound)
    content = 0
    for coefficient in polynomial.all_coeffs():
        content = gcd(content, abs(int(coefficient)))
    primitive_norm = sum(abs(int(coefficient//content))
                         for coefficient in polynomial.all_coeffs())
    assert primitive_norm <= norm


beta_margin = 0.14010786762913624
for m in (10**3, 10**6, 10**9):
    N = int(m**(1/3))
    tangent_log_height = m**0.30
    shift_count = 2*m
    elementary_log_norm = N*log(max(2, N)) + tangent_log_height
    normalized_cost = shift_count*elementary_log_norm/(m*m)
    if m >= 10**9:
        assert normalized_cost < beta_margin
    r = N
    transition_cost = r*r*log(r + 1)/(m*m)
    assert transition_cost < 0.01


for m in (100, 1000, 10000):
    N = max(1, int(m**(1/3)))
    dimension = max(2, int(m**0.2))
    H = N*dimension*m
    retained_lower_bound = (1 - 2*N/H)**dimension
    assert retained_lower_bound > 0.9

print("note2213 Cayley coefficient norm and sublinear hierarchy verified")

