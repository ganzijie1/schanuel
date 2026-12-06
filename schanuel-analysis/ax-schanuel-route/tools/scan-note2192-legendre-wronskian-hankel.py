#!/usr/bin/env python3
"""Fast exact primitive scan for P_n(3)*(A_n S+B_n)."""

from math import gcd, lcm, log

import sympy as sp


S = sp.symbols("S")
max_n = 70
I = [sp.Integer(0)] * (max_n + 1)
A = [sp.Integer(0)] * (max_n + 1)
I[0], I[1] = S, 3*S - 2
A[0], A[1] = sp.Integer(1), sp.Integer(3)
for n in range(1, max_n):
    divisor = sp.Integer(n + 1)
    I[n+1] = sp.cancel((3*(2*n+1)*I[n] - n*I[n-1]) / divisor)
    A[n+1] = sp.cancel((3*(2*n+1)*A[n] - n*A[n-1]) / divisor)
    assert sp.denom(A[n+1]) == 1

# Exact discrete Wronskian.
for n in range(1, max_n + 1):
    wronskian = sp.simplify(A[n]*I[n-1] - A[n-1]*I[n])
    assert wronskian == sp.Rational(2, n)

for m in range(2, 9):
    for n0 in (1, m):
        matrix = sp.Matrix(m, m, lambda i, j: A[n0+i+j] * I[n0+i+j])
        determinant = sp.Poly(sp.cancel(matrix.det()), S)
        denominator = 1
        for coefficient in determinant.all_coeffs():
            denominator = lcm(denominator, int(sp.denom(coefficient)))
        integers = [int(coefficient * denominator)
                    for coefficient in determinant.all_coeffs()]
        content = 0
        for coefficient in integers:
            content = gcd(content, abs(coefficient))
        primitive = sp.Poly(sum(
            sp.Integer(integers[i] // content) * S**(determinant.degree()-i)
            for i in range(len(integers))), S)
        value = abs(float(sp.N(primitive.as_expr().subs(S, sp.log(2)), 100)))
        height = max(abs(int(coefficient)) for coefficient in primitive.all_coeffs())
        print(m, n0, f"log|primitive|/m^2={log(value)/(m*m):.8f}",
              f"logheight/m^2={log(height)/(m*m):.8f}",
              f"degree={primitive.degree()}",
              f"log(content/den)/m^2={log(content/denominator)/(m*m):.8f}")
        if n0 == 1:
            print("  content", content, sp.factorint(content),
                  "denominator", denominator, sp.factorint(denominator))
