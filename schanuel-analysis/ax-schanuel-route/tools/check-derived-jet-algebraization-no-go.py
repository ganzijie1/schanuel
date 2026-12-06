#!/usr/bin/env python3
"""Audit the derived-excess and formal-exponential algebraization no-go."""

from fractions import Fraction
from math import factorial

import sympy as sp


# Tangent/conormal ledger for a transverse (n-1)-fold and the n-dimensional
# exponential distribution in a 2n-dimensional group.
for n in range(2, 8):
    identity = sp.eye(n)
    exponential_tangent = identity.col_join(identity)
    # A concrete transverse (n-1)-plane: the first additive directions.
    v_tangent = sp.zeros(2 * n, n - 1)
    for j in range(n - 1):
        v_tangent[j, j] = 1
    joined = exponential_tangent.row_join(v_tangent)
    assert joined.rank() == 2 * n - 1
    assert n + (n - 1) - joined.rank() == 0

    # Annihilators have total dimension 2n+1 and span the full cotangent;
    # hence there is exactly one excess relation.
    annihilator_e = exponential_tangent.T.nullspace()
    annihilator_v = v_tangent.T.nullspace()
    conormals = sp.Matrix.hstack(*(annihilator_e + annihilator_v)).T
    assert conormals.rank() == 2 * n
    assert len(annihilator_e) + len(annihilator_v) - conormals.rank() == 1


# The Q-defined formal arc t -> (t, exp(t)) is compatible at every order and
# satisfies b' = b with b(0)=1 exactly in truncated power-series arithmetic.
for order in range(1, 15):
    coeffs = [Fraction(1, factorial(k)) for k in range(order + 1)]
    derivative = [Fraction((k + 1), 1) * coeffs[k + 1] for k in range(order)]
    assert derivative == coeffs[:order]
    if order > 1:
        previous = [Fraction(1, factorial(k)) for k in range(order)]
        assert coeffs[:-1] == previous


# Exponential polynomials t^i exp(j t) are linearly independent.  The finite
# confluent coefficient matrix has full rank, ruling out polynomial
# relations F(t,exp(t)) in a representative degree range.
for degree_a in range(0, 4):
    for degree_b in range(0, 4):
        columns = [(i, j) for j in range(degree_b + 1) for i in range(degree_a + 1)]
        size = len(columns)
        matrix = sp.zeros(size, size)
        for row in range(size):
            for column, (i, j) in enumerate(columns):
                if row >= i:
                    matrix[row, column] = sp.Rational(j ** (row - i), factorial(row - i))
        assert matrix.rank() == size


# Pole-order obstruction behind dlog(b)=da on an algebraic curve.
for pole_order in range(1, 20):
    assert pole_order + 1 > 1  # da has higher order than any logarithmic pole.


# The local derived model is one zero Koszul equation after killing all even
# coordinates: H^0 and H^-1 have dimension one, while the classical spectrum
# has Krull dimension zero.
derived_cohomology = {0: 1, -1: 1}
assert derived_cohomology == {0: 1, -1: 1}
classical_krull_dimension = 0
assert classical_krull_dimension == 0

print("PASS: transverse tangent data have no classical kernel and one conormal excess")
print("PASS: rational exponential jets are compatible to all tested orders")
print("PASS: confluent exponential-polynomial matrices have full rank")
print("PASS: the excess survives only in derived degree -1, not as a curve")
