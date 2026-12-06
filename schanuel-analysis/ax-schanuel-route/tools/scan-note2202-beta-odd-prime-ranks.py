#!/usr/bin/env python3
"""Odd-prime rank scan for redundant cleared symmetric-beta blocks."""

from math import gcd, lcm

import sympy as sp


def rank_mod(matrix, prime):
    a = [[value % prime for value in row] for row in matrix]
    rows, columns = len(a), len(a[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if a[i][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inverse = pow(a[pivot_row][column], -1, prime)
        a[pivot_row] = [(inverse*x) % prime for x in a[pivot_row]]
        for i in range(rows):
            if i != pivot_row and a[i][column]:
                factor = a[i][column]
                a[i] = [(a[i][j] - factor*a[pivot_row][j]) % prime
                        for j in range(columns)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def pivot_columns_mod(matrix, prime):
    a = [[value % prime for value in row] for row in matrix]
    rows, columns = len(a), len(a[0])
    pivot_row = 0
    pivots = []
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if a[i][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inverse = pow(a[pivot_row][column], -1, prime)
        a[pivot_row] = [(inverse*x) % prime for x in a[pivot_row]]
        for i in range(rows):
            if i != pivot_row and a[i][column]:
                factor = a[i][column]
                a[i] = [(a[i][j] - factor*a[pivot_row][j]) % prime
                        for j in range(columns)]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivots


max_m = 40
max_index = 3*max_m + 4
A = [sp.Integer(0)]*(max_index + 1)
B = [sp.Rational(0)]*(max_index + 1)
A[0], A[1] = sp.Integer(1), sp.Integer(3)
B[0], B[1] = sp.Rational(0), sp.Rational(-2)
for n in range(1, max_index):
    divisor = sp.Integer(n + 1)
    A[n + 1] = sp.cancel((3*(2*n + 1)*A[n] - n*A[n - 1])/divisor)
    B[n + 1] = sp.cancel((3*(2*n + 1)*B[n] - n*B[n - 1])/divisor)


def lcm_upto(n):
    value = 1
    for j in range(1, n + 1):
        value = lcm(value, j)
    return value


primes = list(sp.primerange(3, 80))
records = []
for m in range(1, max_m + 1):
    successful = None
    last_bad = None
    for redundancy in range(1, m + 1):
        K = m + redundancy
        coefficient_a = [[0]*K for _ in range(m)]
        coefficient_b = [[0]*K for _ in range(m)]
        for i in range(m):
            for j in range(K):
                delta = lcm_upto(1 + m - 1 + j)
                index = 1 + i + j
                coefficient_a[i][j] = int(delta*A[index])
                coefficient_b[i][j] = int(delta*B[index])
        bad_prime = None
        for prime in primes:
            full = False
            for value_s in range(prime):
                evaluated = [[coefficient_a[i][j]*value_s + coefficient_b[i][j]
                              for j in range(K)] for i in range(m)]
                if rank_mod(evaluated, prime) == m:
                    full = True
                    break
            if not full:
                bad_prime = prime
                break
        if bad_prime is None:
            successful = redundancy
            break
        last_bad = bad_prime
    records.append((m, successful))
    print("m", m, "minimal_redundancy", successful,
          "ratio", successful/m if successful is not None else None,
          "last_bad_prime", last_bad)

assert all(redundancy is not None for _, redundancy in records)
for m in (7, 11, 19, 29, 40):
    K = 2*m
    ca = [[0]*K for _ in range(m)]
    cb = [[0]*K for _ in range(m)]
    for i in range(m):
        for j in range(K):
            delta = lcm_upto(m + j)
            index = 1 + i + j
            ca[i][j] = int(delta*A[index])
            cb[i][j] = int(delta*B[index])
    for value_s in range(3):
        evaluated = [[ca[i][j]*value_s + cb[i][j] for j in range(K)]
                     for i in range(m)]
        pivots = pivot_columns_mod(evaluated, 3)
        if len(pivots) == m:
            print("p3_pivots", m, "S", value_s, pivots)
            break
print(f"note2202 minimal odd-prime redundancies computed through m={max_m} and p<80")
