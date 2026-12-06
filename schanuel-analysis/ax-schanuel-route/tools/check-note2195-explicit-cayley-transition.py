#!/usr/bin/env python3
"""Exact coefficientwise Cayley-to-confluent transition of Note 2195."""

import sympy as sp


a = sp.symbols("a", nonzero=True)
x = (a - 1)/(a + 1)
y = x**2

for r in range(0, 5):
    N = sp.zeros(r + 1)
    for h in range(r):
        N[h, h + 1] = 1
    E = a*sp.eye(r + 1) + N
    X = sp.simplify((E - sp.eye(r + 1))*(E + sp.eye(r + 1)).inv())
    Z = sp.simplify((X**2 - y*sp.eye(r + 1))/y)

    U = sp.zeros(r + 1)
    for h in range(r + 1):
        for k in range(r + 1):
            U[h, k] = sp.factor(y**k * (X*Z**k)[0, h])
            if k > h:
                assert U[h, k] == 0

    for h in range(r + 1):
        diagonal = x*y**h*(4/(a**2 - 1))**h
        assert sp.simplify(U[h, h] - diagonal) == 0

    sigma = sp.Rational(r*(r + 1), 2)
    determinant = x**(r + 1)*y**sigma*(4/(a**2 - 1))**sigma
    assert sp.simplify(U.det() - determinant) == 0

    # A[n,h]=[N^h]X^(2n+1), V[n,k]=binom(n,k)y^(n-k), A=V U^t.
    A = sp.Matrix(r + 1, r + 1,
                  lambda n, h: sp.expand(X**(2*n + 1))[0, h])
    V = sp.Matrix(r + 1, r + 1,
                  lambda n, k: sp.binomial(n, k)*y**(n-k))
    assert sp.simplify(A - V*U.T) == sp.zeros(r + 1)

print("note2195 explicit Cayley transition checks passed")
