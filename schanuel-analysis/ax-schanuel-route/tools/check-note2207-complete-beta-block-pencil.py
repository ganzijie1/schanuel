#!/usr/bin/env python3
"""Exact checks for Note 2207's complete beta block pencil."""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

import sympy as sp


def central_delannoy(n):
    return sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))


limit = 20
A = [central_delannoy(n) for n in range(limit)]
B = [Fraction(0)]*limit
for n in range(1, limit):
    B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                  for r in range(1, n + 1))


def mod_fraction(value, p):
    return value.numerator*pow(value.denominator, -1, p) % p


def matrix_inverse_mod(matrix, p):
    n = len(matrix)
    augmented = [[matrix[i][j] % p for j in range(n)]
                 + [int(i == j) for j in range(n)] for i in range(n)]
    for column in range(n):
        pivot = next(i for i in range(column, n) if augmented[i][column])
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        inverse = pow(augmented[column][column], -1, p)
        augmented[column] = [(inverse*x) % p for x in augmented[column]]
        for i in range(n):
            if i != column and augmented[i][column]:
                factor = augmented[i][column]
                augmented[i] = [(augmented[i][j] - factor*augmented[column][j]) % p
                                for j in range(2*n)]
    return [row[n:] for row in augmented]


def multiply(left, right, p):
    return [[sum(left[i][k]*right[k][j] for k in range(len(right))) % p
             for j in range(len(right[0]))] for i in range(len(left))]


def rank_mod(matrix, p):
    a = [[x % p for x in row] for row in matrix]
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


# Entry-level carry factorization K_a = U(B_a T+B_(a+1)I).
for p, q in ((3, 3), (3, 9), (5, 5), (7, 7)):
    low = [A[n] % p for n in range(q)]
    high = [mod_fraction(B[n], p) for n in range(p)]
    L = [[low[1 + r + s] if 1 + r + s < q else 0
          for s in range(q)] for r in range(q)]
    U = [[low[1 + r + s - q] if 1 + r + s >= q else 0
          for s in range(q)] for r in range(q)]
    U_inverse = matrix_inverse_mod(U, p)
    T = multiply(U_inverse, L, p)
    for a in range(min(3, p - 1)):
        pencil = [[(high[a]*T[r][s] + high[a + 1]*int(r == s)) % p
                   for s in range(q)] for r in range(q)]
        factored = multiply(U, pencil, p)
        direct = [[low[(1 + r + s) % q]
                   * high[a + int(1 + r + s >= q)] % p
                   for s in range(q)] for r in range(q)]
        assert factored == direct


x = sp.symbols("x")
resultant_gcds = {}
for h in (2, 3):
    pencil = sp.Matrix([
        [sp.Rational(B[i + j].numerator, B[i + j].denominator)*x
         + sp.Rational(B[i + j + 1].numerator, B[i + j + 1].denominator)
         for j in range(2*h)] for i in range(h)
    ])
    primitive_minors = []
    for columns in combinations(range(2*h), h):
        poly = sp.Poly(pencil[:, columns].det(), x, domain=sp.QQ)
        denominator = sp.ilcm(*[int(c.q) for c in poly.all_coeffs()])
        integral = sp.Poly(sp.expand(poly.as_expr()*denominator), x,
                           domain=sp.ZZ).primitive()[1]
        primitive_minors.append(integral)
    common = 0
    for left, right in combinations(primitive_minors, 2):
        resultant = int(sp.resultant(left.as_expr(), right.as_expr(), x))
        if resultant:
            common = gcd(common, abs(resultant))
    resultant_gcds[h] = common

assert resultant_gcds == {2: 2, 3: 1}, resultant_gcds


# Independent finite-field audit of complete h-block matrices.
for p in (7, 11, 13, 17, 19):
    q = p
    low = [A[n] % p for n in range(q)]
    high = [mod_fraction(B[n], p) for n in range(p)]
    for h in (1, 2, 3):
        if 3*h > p:
            continue
        size = h*q

        def digit(n):
            return low[n % q]*high[n // q] % p

        matrix = [[digit(1 + i + j) for j in range(2*size)]
                  for i in range(size)]
        assert rank_mod(matrix, p) == size, (p, h)

print("note2207 carry pencil and complete-block certificates verified")

