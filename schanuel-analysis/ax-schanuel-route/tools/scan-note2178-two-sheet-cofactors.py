#!/usr/bin/env python3
"""Low-order primitive cofactor ledger for the simplest Note 2167 packet."""

from math import gcd, log

import sympy as sp

x, S = sp.symbols("x S")
qstar = x * (x**4 - x**3 + 2*x**2 - 2*x + 1)
ideal = x * (x - 1) * (1 + x**2)**2


def phi(q):
    dq = sp.expand(sp.diff(q, x) + q)
    endpoint = sp.expand(q.subs(x, 1))
    quotient = sp.Poly(sp.cancel((dq - endpoint) / (1 + x**2)), x)
    rational = 4 * sum(
        coeff / sp.Rational(power + 1)
        for (power,), coeff in quotient.terms()
    )
    return sp.expand(endpoint * S + rational)


def lcm(a, b):
    return abs(a // gcd(a, b) * b)


families = {
    "onehot": lambda m: ([1] + [0] * (m - 1), [1] + [0] * (m - 1)),
    "ones": lambda m: ([1] * m, [1] * m),
    "linear": lambda m: ([r + 1 for r in range(m)], [k + 1 for k in range(m)]),
    "alternating": lambda m: ([1] * m, [(-1) ** k for k in range(m)]),
}

corrections = {
    "unit-alternating": lambda r: (-1) ** r,
    "double-alternating": lambda r: -2 * (-1) ** r,
    "negative": lambda r: -2,
}

for correction_name, gamma in corrections.items():
  for name, boundary in families.items():
    print("FAMILY", correction_name, name)
    for m in range(2, 7):
        alpha, beta = boundary(m)
        entries = []
        for r in range(m):
            row = []
            for k in range(m):
                product = sp.expand(
                    (alpha[r] * qstar + ideal * x**r)
                    * (beta[k] * qstar + ideal * x**k)
                    + gamma(r) * ideal**2 * x**(r+k)
                )
                row.append(phi(product))
            entries.append(row)
        determinant = sp.Poly(sp.factor(sp.Matrix(entries).det()), S)
        A = sp.Rational(determinant.coeff_monomial(S))
        B = sp.Rational(determinant.coeff_monomial(1))
        if A == 0 and B == 0:
            print(m, "zero determinant")
            continue
        den = lcm(int(A.q), int(B.q))
        Ai, Bi = int(A * den), int(B * den)
        content = gcd(abs(Ai), abs(Bi))
        Ai //= content
        Bi //= content
        value = abs(float(sp.N(Ai * (sp.E + sp.pi) + Bi, 40)))
        height = max(abs(Ai), abs(Bi), 1)
        energy = log(value) / log(height) if value and height > 1 else float("nan")
        print(m, "A=", Ai, "B=", Bi, "log|L|/logH=", f"{energy:.6f}")
