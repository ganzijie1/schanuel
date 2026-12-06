#!/usr/bin/env python3
"""Integral and modular audit for Note 2209."""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

import sympy as sp
from sympy import GF
from sympy.polys.matrices import DomainMatrix


def central_delannoy(n):
    return sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))


A = [central_delannoy(n) for n in range(30)]
B = [Fraction(0)]*30
for n in range(1, 30):
    B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                  for r in range(1, n + 1))


states = {
    (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8),
    (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9),
    (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10),
    (3, 7), (3, 8), (3, 9), (3, 10), (3, 11),
    (4, 10), (4, 11), (4, 12),
}
normal = {(1, 3), (2, 4), (2, 5), (3, 7)}


def rational_matrix(height, order):
    return [[B[k - j] if k >= j else Fraction(0)
             for j in range(height + 1)]
            for k in range(height + 1, order)]


candidate_map = {}
for height, order in sorted(states - normal):
    matrix = rational_matrix(height, order)
    if height == 0:
        values = [abs(row[0].numerator) for row in matrix if row[0]]
        divisor = 0
        for value in values:
            divisor = gcd(divisor, value)
    else:
        divisor = 0
        for rows in combinations(range(len(matrix)), height + 1):
            minor = sp.Matrix([
                [sp.Rational(matrix[i][j].numerator, matrix[i][j].denominator)
                 for j in range(height + 1)] for i in rows
            ]).det()
            if minor:
                divisor = gcd(divisor, abs(int(sp.numer(minor))))
    relevant = tuple(sorted(p for p in sp.factorint(divisor) if p >= order))
    if relevant:
        candidate_map[(height, order)] = relevant

assert candidate_map == {
    (1, 4): (19,),
    (2, 6): (11, 23),
    (3, 8): (523, 4619269),
    (4, 10): (15373, 682424663093),
}, candidate_map


def mod_fraction(value, p):
    return value.numerator*pow(value.denominator, -1, p) % p


x = sp.symbols("x")
R = x*x - 6*x + 1


def modular_kernel_data(height, order, p):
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
        numerator_coefficients = [
            sum(vector[j]*mod_fraction(B[k - j], p)
                for j in range(min(k, height) + 1)) % p
            for k in range(height + 1)
        ]
        numerator = sum(numerator_coefficients[k]*x**k
                        for k in range(height + 1))
        gcd_degree = sp.degree(sp.gcd(sp.Poly(denominator, x, modulus=p),
                                      sp.Poly(R, x, modulus=p)))
        data.append((sp.degree(numerator, x), sp.degree(denominator, x),
                     gcd_degree))
    return data


for state, primes in candidate_map.items():
    for p in primes:
        assert modular_kernel_data(*state, p) == [(state[0], state[0], 0)]


exceptional_resultant_primes = {
    (1, 3): (23,),
    (2, 5): (219577,),
    (3, 7): (503, 6481, 2132279),
}
for state, primes in exceptional_resultant_primes.items():
    for p in primes:
        assert modular_kernel_data(*state, p) == [(state[0], state[0], 1)]


# The normal states never acquire an extra kernel dimension at a relevant prime.
for height, order in normal:
    matrix = rational_matrix(height, order)
    rational = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row]
                          for row in matrix])
    rank = rational.rank()
    minor_gcd = 0
    for rows in combinations(range(len(matrix)), rank):
        for columns in combinations(range(height + 1), rank):
            minor = rational.extract(rows, columns).det()
            if minor:
                minor_gcd = gcd(minor_gcd, abs(int(sp.numer(minor))))
    assert minor_gcd == 1


# The full-root cancellation in state (2,4) occurs only at p=5.
residual_for_R = B[3] - 6*B[2] + B[1]
assert residual_for_R == Fraction(25, 3)

# If degree <=1 lowers the numerator degree, the sole relevant prime is 19,
# and its denominator is coprime to R.
degree_drop = B[2]*B[2] - B[1]*B[3]
assert degree_drop == Fraction(-19, 3)
p = 19
d1 = (-mod_fraction(B[3], p)*pow(mod_fraction(B[2], p), -1, p)) % p
linear_denominator = 1 + d1*x
assert sp.degree(sp.gcd(sp.Poly(linear_denominator, x, modulus=p),
                        sp.Poly(R, x, modulus=p))) == 0

print("note2209 terminal divisors, modular kernels, and lift obstructions verified")

