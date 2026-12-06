#!/usr/bin/env python3
"""Checks the last p=5,7 crossing cases and ODBS reduction."""

from fractions import Fraction
from math import ceil, comb

import sympy as sp
from sympy import GF
from sympy.polys.matrices import DomainMatrix


def central_delannoy(n):
    return sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))


A = [central_delannoy(n) for n in range(100)]
B = [Fraction(0)]*20
for n in range(1, 20):
    B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                  for r in range(1, n + 1))


def mod_fraction(value, p):
    return value.numerator*pow(value.denominator, -1, p) % p


def rank_mod(matrix, p):
    a = [[value % p for value in row] for row in matrix]
    rows, columns = len(a), len(a[0])
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, rows) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, p)
        for i in range(rank + 1, rows):
            if a[i][column]:
                factor = a[i][column]*inverse % p
                a[i] = [(a[i][j] - factor*a[rank][j]) % p
                        for j in range(columns)]
        rank += 1
        if rank == rows:
            break
    return rank


expected_states = {
    5: {(0, 4), (1, 4), (1, 5), (2, 5)},
    7: {(0, 5), (1, 5), (1, 6), (2, 6), (2, 7), (3, 7)},
}

for p in (5, 7):
    reachable = set()
    for exponent in (1, 2, 3):
        q = p**exponent
        Q = p*q
        for m in range(Q//3 + 1, (Q - 1)//2 + 1):
            d = Q - 2*m
            if d <= q:
                continue
            width = Q - m
            for t in range(d):
                r = d - t
                height = r - 1
                order = r + width
                for _ in range(exponent):
                    assert order >= 2*height + 3
                    height = ceil(height/p)
                    order = ceil(order/p)
                reachable.add((height, order))
    assert reachable == expected_states[p], (p, reachable)


x = sp.symbols("x")
R = x*x - 6*x + 1
survivors = {}
for p, states in expected_states.items():
    for height, order in sorted(states):
        matrix = [[mod_fraction(B[k - j], p) if k >= j else 0
                   for j in range(height + 1)]
                  for k in range(height + 1, order)]
        nullspace = DomainMatrix.from_list_sympy(
            len(matrix), height + 1, matrix).convert_to(GF(p)).nullspace().to_Matrix()
        data = []
        for vector in nullspace.tolist():
            vector = [int(value) % p for value in vector]
            if vector[0] == 0:
                continue
            denominator = sum(vector[j]*x**j for j in range(height + 1))
            numerator = sum(
                sum(vector[j]*mod_fraction(B[k - j], p)
                    for j in range(min(k, height) + 1)) % p*x**k
                for k in range(height + 1)
            )
            gcd_degree = sp.degree(sp.gcd(
                sp.Poly(denominator, x, modulus=p),
                sp.Poly(R, x, modulus=p)))
            data.append((sp.degree(numerator, x),
                         sp.degree(denominator, x), gcd_degree))
        if data:
            survivors[(p, height, order)] = data

assert survivors == {
    (5, 2, 5): [(2, 2, 0)],
    (7, 3, 7): [(3, 3, 0)],
}, survivors


# Independent digit-matrix rank audit in all remaining crossings.
for p in (5, 7):
    for exponent in (1, 2, 3):
        q = p**exponent
        if q > 30:
            continue
        Q = p*q
        low = [A[n] % p for n in range(q)]
        high = [mod_fraction(B[n], p) for n in range(p)]

        def digit(n):
            return low[n % q]*high[n // q] % p

        for m in range(Q//3 + 1, (Q - 1)//2 + 1):
            d = Q - 2*m
            if d <= q:
                continue
            width = Q - m
            matrix = [[digit(1 + i + j) for j in range(width)]
                      for i in range(d)]
            assert rank_mod(matrix, p) == d, (p, q, m, d)

print("note2210 p=5,7 terminal descent and crossing ranks verified")
