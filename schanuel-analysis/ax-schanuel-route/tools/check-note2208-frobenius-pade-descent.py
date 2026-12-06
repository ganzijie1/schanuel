#!/usr/bin/env python3
"""Checks for Note 2208's Frobenius--Pade descent."""

from fractions import Fraction
from math import ceil, comb

import sympy as sp


def central_delannoy(n):
    return sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))


A = [central_delannoy(n) for n in range(30)]
B = [Fraction(0)]*30
for n in range(1, 30):
    B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                  for r in range(1, n + 1))


def mod_fraction(value, p):
    return value.numerator*pow(value.denominator, -1, p) % p


def derivative(poly, p):
    return [(i*poly[i]) % p for i in range(1, len(poly))]


def convolution(left, right, p):
    out = [0]*(len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] = (out[i + j] + x*y) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def add(left, right, p):
    out = [0]*max(len(left), len(right))
    for i in range(len(out)):
        out[i] = ((left[i] if i < len(left) else 0)
                  + (right[i] if i < len(right) else 0)) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


# R F_q'-(3-X)F_q=0 for representative positive digit layers.
for p, q in ((3, 3), (3, 9), (5, 5), (5, 25), (7, 7)):
    low = [A[n] % p for n in range(q)]
    high = [mod_fraction(B[n], p) for n in range(p)]
    F = [0]*(p*q)
    for a in range(p):
        for b in range(q):
            F[a*q + b] = low[b]*high[a] % p
    lhs = convolution([1, -6 % p, 1], derivative(F, p), p)
    lhs = add(lhs, [(-3*x) % p for x in F], p)
    lhs = add(lhs, [0] + F, p)
    assert lhs == [0], (p, q, lhs)


# Exact terminal states and strictness of every intermediate descent.
reachable = set()
for p in (3, 5, 7, 11, 13, 17, 19):
    for exponent in (1, 2):
        q = p**exponent
        if q > 400:
            continue
        for m in range(q, min(4*q, p*q//3 + 1)):
            for t in range(m):
                r = m - t
                height = r - 1
                order = r + 2*m
                for _ in range(exponent):
                    assert order >= 2*height + 3
                    height = ceil(height/p)
                    order = ceil(order/p)
                reachable.add((height, order))

expected = {
    (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8),
    (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9),
    (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10),
    (3, 7), (3, 8), (3, 9), (3, 10), (3, 11),
    (4, 10), (4, 11), (4, 12),
}
assert reachable == expected, (reachable - expected, expected - reachable)


# Characteristic-zero terminal Pade kernels.
possible = []
kernel_vectors = {}
for height, order in sorted(expected):
    matrix = sp.Matrix([
        [sp.Rational(B[k - j].numerator, B[k - j].denominator)
         if k >= j else 0
         for j in range(height + 1)]
        for k in range(height + 1, order)
    ])
    vectors = [v for v in matrix.nullspace() if v[0] != 0]
    if vectors:
        possible.append((height, order))
        kernel_vectors[(height, order)] = vectors

assert possible == [(1, 3), (2, 4), (2, 5), (3, 7)]
assert len(kernel_vectors[(1, 3)]) == 1
assert len(kernel_vectors[(2, 4)]) == 2
assert len(kernel_vectors[(2, 5)]) == 1
assert len(kernel_vectors[(3, 7)]) == 1


x = sp.symbols("x")
R = x*x - 6*x + 1
expected_resultants = {
    (1, 3): 23,
    (2, 5): 219577,
    (3, 7): 503*6481*2132279,
}
for state, expected_resultant in expected_resultants.items():
    vector = kernel_vectors[state][0]
    denominator = sum(vector[j]*x**j for j in range(len(vector)))
    poly = sp.Poly(denominator, x, domain=sp.QQ)
    clearing = sp.ilcm(*[int(c.q) for c in poly.all_coeffs()])
    primitive = sp.Poly(sp.expand(poly.as_expr()*clearing), x,
                        domain=sp.ZZ).primitive()[1]
    resultant = abs(int(sp.resultant(R, primitive.as_expr(), x)))
    assert resultant == expected_resultant, (state, primitive, resultant)

print("note2208 homogeneous descent and finite terminal Pade table verified")

