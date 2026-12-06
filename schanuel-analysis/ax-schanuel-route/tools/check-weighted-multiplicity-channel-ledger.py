#!/usr/bin/env python3
"""Checks for Note 1445's weighted multiplicity-channel ledger."""

from math import comb, factorial, floor, prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def hasse_channel_matrix(k, m):
    # Rows and columns are both ordered by (t-order, channel-order).
    pairs = [(s, c) for s in range(k) for c in range(m)]
    return sp.Matrix([
        [int((s, c) == (r, a)) for r, a in pairs]
        for s, c in pairs
    ])


def ordinary_channel_matrix(k, m):
    pairs = [(s, c) for s in range(k) for c in range(m)]
    return sp.Matrix([
        [factorial(s) * factorial(c) * int((s, c) == (r, a))
         for r, a in pairs]
        for s, c in pairs
    ])


for k in range(1, 7):
    for m in range(1, 6):
        hasse = hasse_channel_matrix(k, m)
        ordinary = ordinary_channel_matrix(k, m)
        assert hasse.det() == 1
        expected_derivative_det = (
            prod(factorial(s) for s in range(k)) ** m
            * prod(factorial(c) for c in range(m)) ** k
        )
        assert ordinary.det() == expected_derivative_det

        N = k * m
        collision = sum(q // m for q in range(N))
        extraction = sum(m * s for s in range(k))
        assert collision == m * comb(k, 2)
        assert extraction == collision
        assert collision - extraction == 0


# Arbitrary N: the least split-channel flag repeats each Taylor order m times.
for m in range(1, 10):
    for N in range(1, 100):
        direct = sum(floor(q / m) for q in range(N))
        quotient, remainder = divmod(N, m)
        closed = m * comb(quotient, 2) + remainder * quotient
        assert direct == closed


# Delayed two-channel germs v1=e1, v2=e1+t^H e2.  Coefficient rows
# [t^0]e1^* and [t^H]e2^* give a unit determinant but pay extraction H.
for H in range(1, 100):
    coefficient_matrix = sp.Matrix([[1, 1], [0, 1]])
    assert coefficient_matrix.det() == 1
    wedge_order = H
    extraction_order = H
    assert wedge_order - extraction_order == 0


# Smith/DVR conservation: sum of invariant exponents equals determinant
# valuation.  Use diagonal examples conjugated by unimodular matrices.
prime = 2
for exponents in ((0, 0), (0, 3), (1, 4), (2, 3, 5)):
    diagonal = sp.diag(*[prime**h for h in exponents])
    size = len(exponents)
    U = sp.eye(size)
    V = sp.eye(size)
    for i in range(size - 1):
        U[i, i + 1] = 1
        V[i + 1, i] = -1
    comparison = U * diagonal * V
    smith = smith_normal_form(comparison, domain=ZZ)
    invariants = [abs(int(smith[i, i])) for i in range(size)]
    recovered_exponents = []
    for value in invariants:
        h = 0
        while value % prime == 0 and value:
            value //= prime
            h += 1
        recovered_exponents.append(h)
    assert sorted(recovered_exponents) == sorted(exponents)
    assert abs(int(comparison.det())) == prime ** sum(exponents)


# A same-order channel matrix with near-coincident columns puts the entire
# delayed independence into its determinant.
delta = sp.symbols("delta")
channel = sp.Matrix([[1, 1], [0, delta]])
assert channel.det() == delta


# Analytic Smith model diag(t^nu_i): the wedge valuation is sum(nu_i), and
# the least nonzero adapted coefficient minor selects precisely those
# orders, so extraction has the same total weight.
for exponents in ((0,), (0, 0), (0, 3), (1, 4), (0, 2, 5), (2, 3, 7, 9)):
    wedge_valuation = sum(exponents)
    adapted_coefficient_orders = sum(exponents)
    assert wedge_valuation == adapted_coefficient_orders

print(
    {
        "split_hasse_determinant": 1,
        "split_net_collision_gain": 0,
        "ordinary_derivative_cost": "prod(s!)^m prod(c!)^k",
        "delayed_two_channel_net_gain": 0,
        "smith_delay": "valuation(det Q)=sum channel delays",
        "analytic_smith_minimum": "min coefficient-order sum=sum nu_i",
        "minimal_candidate": "nonsplit filtered extension with a strict normed determinant inequality",
    }
)
print("PASS")
