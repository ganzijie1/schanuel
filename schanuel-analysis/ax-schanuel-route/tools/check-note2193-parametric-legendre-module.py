#!/usr/bin/env python3
"""Exact checks for Note 2193's parametric Legendre beta module."""

import sympy as sp


z, L = sp.symbols("z L")
N = 10
A = [sp.Integer(0)] * (N + 1)
I = [sp.Integer(0)] * (N + 1)
A[0] = 1 / z
A[1] = (z + 2) / z**3
I[0] = L / z
I[1] = (z + 2) * L / z**3 - 2 / z**2

for n in range(1, N):
    A[n + 1] = sp.cancel(((2*n + 1)*(z + 2)*A[n] - n*A[n - 1]) /
                         ((n + 1)*z**2))
    I[n + 1] = sp.cancel(((2*n + 1)*(z + 2)*I[n] - n*I[n - 1]) /
                         ((n + 1)*z**2))

x = 1 + 2/z
for n in range(N + 1):
    assert sp.simplify(A[n] - z**(-n-1)*sp.legendre(n, x)) == 0
    assert sp.Poly(I[n], L).degree() == 1
    assert sp.simplify(sp.diff(I[n], L) - A[n]) == 0

for n in range(1, N + 1):
    W = sp.cancel(A[n]*I[n - 1] - A[n - 1]*I[n])
    assert sp.simplify(W - sp.Rational(2, n)/z**(2*n + 1)) == 0

# The logarithmic polynomial module is horizontal for d/dz after L=log(1+z).
for m in range(1, 9):
    for k in range(m + 1):
        formal_derivative = sp.diff(L**k, L) / (1 + z)
        assert sp.Poly(formal_derivative, L).degree() <= m

# The actual Note 2168 product-moment Hankel blocks remain in the module.
for ell in (1, 2):
    for m in range(1, 4):
        H = sp.Matrix(m, m, lambda i, j: I[1+i+j]**ell).det()
        H = sp.cancel(H)
        assert sp.Poly(H, L).degree() <= ell*m
        total_derivative = sp.diff(H, z) + sp.diff(H, L)/(1 + z)
        assert sp.Poly(sp.cancel(total_derivative), L).degree() <= ell*m

print("note2193 parametric Legendre module checks passed")
