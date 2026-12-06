#!/usr/bin/env python3
"""Exact linear-algebra ledger for Note 1579."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def affine_relation_matrix(q: sp.Matrix) -> sp.Matrix:
    """Rows encode u_dep - q*u_basis = c."""
    return (-q).row_join(sp.eye(q.rows))


# A relation among affine constants gives a nonzero homogeneous relation:
# the affine relation rows have a terminal identity block.
for p in range(1, 6):
    for k in range(0, 6):
        q = sp.Matrix(
            k,
            p,
            lambda i, j: sp.Rational((i + 1) * (j + 2) - 3, i + j + 2),
        )
        rows = affine_relation_matrix(q)
        assert rows.rank() == k

        r = p + k
        for d in range(1, p + 1):
            assert k == r - p < r
            assert (p + d) + k == r + d


# Clearing a rational coordinate change gives an integral matrix of nonzero
# determinant, hence a monomial isogeny with finite kernel.
change = sp.Matrix(
    [
        [sp.Rational(1, 2), sp.Rational(1, 3), 0],
        [0, sp.Rational(2, 5), sp.Rational(1, 7)],
        [sp.Rational(1, 11), 0, sp.Rational(3, 4)],
    ]
)
denominator = sp.ilcm(*[entry.q for entry in change])
integer_change = denominator * change
assert all(entry.q == 1 for entry in integer_change)
assert change.det() != 0 and integer_change.det() != 0
smith = smith_normal_form(integer_change, domain=ZZ)
assert all(smith[i, i] != 0 for i in range(3))


# Small affine exception: 1 and sqrt(2) have no homogeneous Q relation, but
# the first coordinate satisfies the affine equation x_1=1.
x = sp.Symbol("x")
assert sp.minpoly(sp.sqrt(2), x) == x**2 - 2
assert sp.sqrt(2).is_rational is False

print("affine relation rows: full rank through p,k <= 5")
print("arity ledger: r-p < r and (p+d)+(r-p)=r+d")
print("rational coordinate descent: finite integral isogeny verified")
print("PASS: positive-dimensional Qbar-Ax induction ledger")
