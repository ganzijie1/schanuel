#!/usr/bin/env python3
"""Test explicit odd-prime beta pivot windows suggested by Note 2203."""

from math import lcm

import sympy as sp


max_m = 40
max_index = 3*max_m + 2
A = [sp.Integer(0)]*(max_index + 1)
B = [sp.Rational(0)]*(max_index + 1)
A[0], A[1] = sp.Integer(1), sp.Integer(3)
B[0], B[1] = sp.Rational(0), sp.Rational(-2)
for n in range(1, max_index):
    A[n + 1] = sp.cancel((3*(2*n + 1)*A[n] - n*A[n - 1])/sp.Integer(n + 1))
    B[n + 1] = sp.cancel((3*(2*n + 1)*B[n] - n*B[n - 1])/sp.Integer(n + 1))


def mod_rat(value, prime):
    value = sp.Rational(value)
    return int(value.p) % prime * pow(int(value.q) % prime, -1, prime) % prime


def determinant_nonzero(matrix, prime):
    a = [[value % prime for value in row] for row in matrix]
    rows = len(a)
    rank = 0
    for column in range(rows):
        pivot = next((i for i in range(rank, rows) if a[i][column]), None)
        if pivot is None:
            return False
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, prime)
        for i in range(rank + 1, rows):
            factor = a[i][column]*inverse % prime
            for j in range(column, rows):
                a[i][j] = (a[i][j] - factor*a[rank][j]) % prime
        rank += 1
    return True


D = [1]*(3*max_m + 2)
for n in range(1, len(D)):
    D[n] = lcm(D[n - 1], n)


def entry(m, i, j, prime, value_s):
    M = m + j
    n = 1 + i + j
    return int(sp.Rational(D[M])*(A[n]*value_s + B[n])) % prime


failures = []
for m in range(2, max_m + 1):
    for prime in list(sp.primerange(3, 120)):
        q = 1
        while q < m:
            q *= prime
        if q <= 2*m:
            columns = list(range(q - m, q))
            case = "full_q_window"
        elif q <= 3*m - 1:
            columns = list(range(m - 1)) + [q - m]
            case = "first_plus_crossing"
        else:
            columns = list(range(m))
            case = "stable_first"
        full = False
        for value_s in range(prime):
            matrix = [[entry(m, i, j, prime, value_s) for j in columns]
                      for i in range(m)]
            if determinant_nonzero(matrix, prime):
                full = True
                break
        if not full:
            failures.append((m, prime, q, case))
            if len(failures) <= 20:
                print("failure", failures[-1])

print("failure_count", len(failures))
assert failures
print("note2205 simple explicit odd-prime window conjecture fails")
