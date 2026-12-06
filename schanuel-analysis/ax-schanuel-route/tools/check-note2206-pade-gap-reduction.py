#!/usr/bin/env python3
"""Checks for Note 2206's beta Padé-gap reduction."""

from fractions import Fraction
from math import ceil, floor


def primes_below(limit):
    return [n for n in range(3, limit, 2)
            if all(n % d for d in range(2, int(n**0.5) + 1))]


def central_delannoy(n):
    from math import comb
    return sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))


def beta_values(limit):
    A = [central_delannoy(n) for n in range(limit + 1)]
    B = [Fraction(0)]*(limit + 1)
    for n in range(1, limit + 1):
        B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                      for r in range(1, n + 1))
    return A, B


def mod_fraction(value, p):
    return value.numerator*pow(value.denominator, -1, p) % p


def convolution(left, right, p):
    out = [0]*(len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] = (out[i + j] + x*y) % p
    return out


def derivative(poly, p):
    return [(i*poly[i]) % p for i in range(1, len(poly))]


def add_poly(left, right, p):
    out = [0]*max(len(left), len(right))
    for i in range(len(out)):
        out[i] = ((left[i] if i < len(left) else 0)
                  + (right[i] if i < len(right) else 0)) % p
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale_shift(poly, scalar, shift, p):
    return [0]*shift + [(scalar*x) % p for x in poly]


def rank_mod(matrix, p):
    a = [[x % p for x in row] for row in matrix]
    rows = len(a)
    columns = len(a[0]) if rows else 0
    pivot = 0
    for column in range(columns):
        chosen = next((r for r in range(pivot, rows) if a[r][column]), None)
        if chosen is None:
            continue
        a[pivot], a[chosen] = a[chosen], a[pivot]
        inverse = pow(a[pivot][column], -1, p)
        for r in range(rows):
            if r != pivot and a[r][column]:
                factor = a[r][column]*inverse % p
                a[r] = [(a[r][c] - factor*a[pivot][c]) % p
                        for c in range(columns)]
        pivot += 1
        if pivot == rows:
            break
    return pivot


# Differential identity and the endpoint coefficients.
A, B = beta_values(110)
A.extend(central_delannoy(n) for n in range(len(A), 601))
for p in primes_below(103):
    G = [mod_fraction(B[n], p) for n in range(p)]
    assert G[0] == G[-1] == 0
    assert G[1] == G[-2] == -2 % p
    lhs = convolution([1, -6 % p, 1], derivative(G, p), p)
    lhs = add_poly(lhs, scale_shift(G, -3, 0, p), p)
    lhs = add_poly(lhs, scale_shift(G, 1, 1, p), p)
    expected = [-2 % p] + [0]*(p - 2) + [2 % p]
    assert lhs == expected, (p, lhs, expected)


# H_q G_p(X^q) has precisely the digit coefficients A_b B_a.
for p in (3, 5, 7, 11, 13):
    for q in (p, p*p):
        if q > 170:
            continue
        low = [A[b] % p for b in range(q)]
        high = [mod_fraction(B[a], p) for a in range(p)]
        inflated = [0]*((p - 1)*q + 1)
        for a, value in enumerate(high):
            inflated[a*q] = value
        product = convolution(low, inflated, p)
        for n, value in enumerate(product):
            assert value == low[n % q]*high[n // q] % p


# The sufficient floor inequalities in the crossing and stable regions.
for p in primes_below(200):
    if p >= 11:
        for a in range(1, (p - 1)//3 + 1):
            lower = min(floor((p + 3*a - 2)/2), p - 2)
            assert lower > 2*a + 2, (p, a, lower)
    for a in range(4, (p - 1)//3 + 1):
        assert min(3*a - 1, p - 2) > 2*a + 2


# Independent rank audit of every region claimed in Section 4.
for p in primes_below(40):
    for exponent in range(1, 5):
        Q = p**exponent
        if Q > 500:
            continue
        q = Q//p
        low = [A[b] % p for b in range(q)]
        high = [mod_fraction(B[a], p) for a in range(p)]

        def digit(n):
            return low[n % q]*high[n // q] % p

        for m in range(q, (Q - 1)//2 + 1):
            if 2*m < Q < 3*m:
                d = Q - 2*m
                if d <= q or p == 3 or p >= 11:
                    width = Q - m
                    matrix = [[digit(1 + i + j) for j in range(width)]
                              for i in range(d)]
                    assert rank_mod(matrix, p) == d, (p, Q, m, d)
            elif Q >= 3*m and m//q >= 4:
                matrix = [[digit(1 + i + j) for j in range(2*m)]
                          for i in range(m)]
                assert rank_mod(matrix, p) == m, (p, Q, m)

print("note2206 Pade identity, Cartier sections, inequalities, and rank regions verified")
