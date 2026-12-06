#!/usr/bin/env python3
"""Exact odd-prime digit reduction for cleared beta rational parts."""

from math import lcm

import sympy as sp


max_n = 80
A = [sp.Integer(0)]*(max_n + 1)
B = [sp.Rational(0)]*(max_n + 1)
A[0], A[1] = sp.Integer(1), sp.Integer(3)
B[0], B[1] = sp.Rational(0), sp.Rational(-2)
for n in range(1, max_n):
    A[n + 1] = sp.cancel((3*(2*n + 1)*A[n] - n*A[n - 1])/sp.Integer(n + 1))
    B[n + 1] = sp.cancel((3*(2*n + 1)*B[n] - n*B[n - 1])/sp.Integer(n + 1))


def mod_rational(value, prime):
    value = sp.Rational(value)
    return (int(value.p) % prime)*pow(int(value.q) % prime, -1, prime) % prime


running_lcm = 1
for M in range(1, 61):
    running_lcm = lcm(running_lcm, M)
    for prime in list(sp.primerange(3, M + 1)):
        q = 1
        while q*prime <= M:
            q *= prime
        assert M < prime*q
        c = (running_lcm // q) % prime
        assert c != 0
        for n in range(M + 1):
            a, b = divmod(n, q)
            lhs = int(sp.Rational(running_lcm)*B[n]) % prime
            rhs = c*(int(A[b]) % prime)*mod_rational(B[a], prime) % prime
            assert lhs == rhs, (M, prime, n, lhs, rhs)

print("note2203 beta digit reduction checks passed")
