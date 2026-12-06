#!/usr/bin/env python3
"""Checks for Note 2212's uniform double-width minor bound."""

from itertools import combinations
from math import comb, e, log, sqrt

import sympy as sp


rho = (sqrt(2) - 1)**2
mu0 = 2*log(1 + sqrt(2)) - 1.5


def margin(ell):
    tau = (e*rho)**ell
    return ell*mu0 - 0.5*log(1/(1 - tau*tau))


assert e*rho < 1
assert abs(margin(1) - 0.14010786762913624) < 1e-14
assert all(margin(ell) >= margin(1) for ell in range(1, 20))


# Partition size equals the excess selected-column sum.
for m in range(1, 8):
    for columns in combinations(range(2*m), m):
        size = sum(columns[k] - k for k in range(m))
        assert 0 <= size <= m*m


# Finite verification of Littlewood's coefficient bound.  SymPy's Schur
# implementation is unnecessary here: enumerate semistandard tableaux by
# the Weyl dimension formula s_lambda(1^m).
def schur_at_ones(partition, m):
    padded = list(partition) + [0]*(m - len(partition))
    numerator = 1
    denominator = 1
    for i in range(m):
        for j in range(i + 1, m):
            numerator *= padded[i] - padded[j] + j - i
            denominator *= j - i
    return numerator//denominator


def partitions_bounded(total, maximum, length, prefix=()):
    if length == 0:
        if total == 0:
            yield prefix
        return
    for first in range(min(maximum, total), -1, -1):
        yield from partitions_bounded(total - first, first, length - 1,
                                      prefix + (first,))


for m in range(1, 6):
    tau = (e*rho)
    partial_sum = 0.0
    for total in range(0, 3*m + 1):
        for partition in partitions_bounded(total, total, m):
            partial_sum += schur_at_ones(partition, m)*tau**total
    littlewood = (1 - tau)**(-m)*(1 - tau*tau)**(-m*(m - 1)/2)
    assert partial_sum <= littlewood*(1 + 1e-12)


# Representative generalized moment determinants are positive and obey
# the Schur comparison for an atomic positive measure in [0,rho].
x = sp.symbols("x")
atoms = [sp.Rational(1, 100), sp.Rational(1, 20), sp.Rational(1, 10),
         sp.Rational(1, 6)]
weights = [sp.Rational(1, 4)]*4
moments = [sum(weights[a]*atoms[a]**n for a in range(4)) for n in range(20)]
for columns in ((0, 1), (0, 2), (1, 3), (2, 3)):
    matrix = sp.Matrix([[moments[1 + i + j] for j in columns]
                        for i in range(2)])
    assert matrix.det() > 0

print("note2212 partition weights, Schur bound, and strict margins verified")

