#!/usr/bin/env python3
"""Symbolic Cayley powers on nilpotent Jordan blocks."""

import sympy as sp


a = sp.symbols("a", nonzero=True)
x = (a - 1) / (a + 1)

# Full symbolic rational matrix powers grow rapidly.  Levels through four
# audit every formula shape; the nilpotent-binomial proof is all-order.
for r in range(0, 5):
    size = r + 1
    N = sp.zeros(size)
    for i in range(r):
        N[i, i + 1] = 1
    E = a * sp.eye(size) + N
    X = sp.simplify((E - sp.eye(size)) * (E + sp.eye(size)).inv())

    # Verify the exact Taylor coefficients of the Cayley transform.
    expected = x * sp.eye(size)
    for h in range(1, r + 1):
        ch = (-1) ** (h - 1) * 2 / (a + 1) ** (h + 1)
        expected += ch * N**h
    assert sp.simplify(X - expected) == sp.zeros(size)

    # Interpolate the coefficient of N^h as x^m times a degree-h polynomial.
    for h in range(r + 1):
        values = []
        for m in range(h + 2):
            coefficient = sp.expand(X**m)[0, h]
            values.append(sp.simplify(coefficient / x**m))
        mvar = sp.symbols("m")
        polynomial = sp.interpolate([(m, values[m]) for m in range(h + 1)], mvar)
        assert sp.Poly(polynomial, mvar).degree() == h
        assert sp.simplify(polynomial.subs(mvar, h + 1) - values[h + 1]) == 0
        leading = sp.Poly(polynomial, mvar).LC()
        target = (2 / (a**2 - 1))**h / sp.factorial(h)
        assert sp.simplify(leading - target) == 0

    # Odd powers have exact confluent rank r+1 at generic numeric alpha.
    Xnum = X.subs(a, sp.Rational(3, 2))
    collocation = sp.Matrix(r + 1, r + 1, lambda n, h:
                            sp.expand(Xnum**(2*n + 1))[0, h])
    assert collocation.det() != 0

print("PASS note2183: Cayley powers realize every confluent Jordan direction with the exact nonzero leading coefficient")
