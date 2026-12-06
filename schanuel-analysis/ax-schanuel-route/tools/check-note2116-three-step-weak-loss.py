#!/usr/bin/env python3
"""Symbolic checks for Note 2116's free class-three torsor calculation."""

from __future__ import annotations

import sympy as sp


# Coordinates in the basis X,Y,Z,U,V.
x, y, z, u, v = sp.symbols("x y z u v")
xp, yp, zp, up, vp = sp.symbols("xp yp zp up vp")


def bracket(a, b):
    """Bracket for [X,Y]=Z, [X,Z]=U, [Y,Z]=V."""
    ax, ay, az, _au, _av = a
    bx, by, bz, _bu, _bv = b
    return sp.Matrix([
        0,
        0,
        ax * by - ay * bx,
        ax * bz - az * bx,
        ay * bz - az * by,
    ])


a = sp.Matrix([x, y, z, u, v])
b = sp.Matrix([xp, yp, zp, up, vp])
ab = bracket(a, b)
bch = sp.simplify(
    a + b + ab / 2
    + (bracket(a, ab) + bracket(b, bracket(b, a))) / 12
)
c = x * yp - y * xp
expected = sp.Matrix([
    x + xp,
    y + yp,
    z + zp + c / 2,
    u + up + (x * zp - z * xp) / 2 + c * (x - xp) / 12,
    v + vp + (y * zp - z * yp) / 2 + c * (y - yp) / 12,
])
assert all(sp.expand(entry) == 0 for entry in bch - expected)

# Jacobi identity on generic symbolic vectors.
x2, y2, z2, u2, v2 = sp.symbols("x2 y2 z2 u2 v2")
d = sp.Matrix([x2, y2, z2, u2, v2])
jacobi = (
    bracket(a, bracket(b, d))
    + bracket(b, bracket(d, a))
    + bracket(d, bracket(a, b))
)
assert all(sp.expand(entry) == 0 for entry in jacobi)

# A pair in ker(dz) has bracket Z-coordinate equal to its horizontal determinant.
ax, ay, au, av, bx, by, bu, bv = sp.symbols(
    "ax ay au av bx by bu bv"
)
A = sp.Matrix([ax, ay, 0, au, av])
B = sp.Matrix([bx, by, 0, bu, bv])
assert sp.expand(bracket(A, B)[2] - (ax * by - ay * bx)) == 0

# Dimension and TAGPRE ledgers.
ambient_dim = 5
max_restricted_dim = 1 + 2
weak_loss = ambient_dim - max_restricted_dim
assert weak_loss == 2
assert 2 - 1 - weak_loss == -1

print("PASS: Note 2116 BCH law, horizontal-rank obstruction, and weak-loss ledger")
