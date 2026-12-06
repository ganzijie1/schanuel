#!/usr/bin/env python3
"""Two-adic upper bounds from integer specializations of the beta block."""

from math import lcm, log

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


max_m = 18
max_index = 3*max_m + 3
A = [sp.Integer(0)]*(max_index + 1)
B = [sp.Rational(0)]*(max_index + 1)
A[0], A[1] = sp.Integer(1), sp.Integer(3)
B[0], B[1] = sp.Rational(0), sp.Rational(-2)
for n in range(1, max_index):
    A[n + 1] = sp.cancel((3*(2*n + 1)*A[n] - n*A[n - 1])/sp.Integer(n + 1))
    B[n + 1] = sp.cancel((3*(2*n + 1)*B[n] - n*B[n - 1])/sp.Integer(n + 1))


def lcm_upto(n):
    value = 1
    for j in range(1, n + 1):
        value = lcm(value, j)
    return value


def v2(value):
    value = abs(int(value))
    exponent = 0
    while value and value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


margin = 2*log(1 + 2**0.5) - 1.5
for m in range(1, max_m + 1):
    K = 2*m
    bounds = []
    for value_s in (0, 1):
        matrix = sp.Matrix(m, K, lambda i, j:
            int(lcm_upto(m + j)*(A[1 + i + j]*value_s + B[1 + i + j])))
        diagonal = smith_normal_form(matrix, domain=sp.ZZ)
        valuation = sum(v2(diagonal[i, i]) for i in range(m))
        bounds.append(valuation)
    best = min(bounds)
    if m >= 2:
        q = 1
        while q < m:
            q *= 2
        start = q - m
        matrix0 = sp.Matrix(m, 2*m, lambda i, j:
            int(lcm_upto(m + j)*B[1 + i + j]))
        selected = matrix0[:, range(start, start + m)]
        assert v2(selected.det()) == m
        reduced_mod_two = sp.Matrix(m, m, lambda i, c:
            (selected[i, c] // 2) % 2)
        expected = sp.Matrix(m, m, lambda i, c:
                             1 if int(i) + int(c) >= m - 1 else 0)
        assert reduced_mod_two == expected
    normalized = best*log(2)/(m*m)
    print("m", m, "v2_upper", best,
          "normalized", f"{normalized:.8f}",
          "below_margin", normalized < margin)

print("note2204 two-adic Smith upper bounds computed")
