#!/usr/bin/env python3
"""Exact diagonal grouped-carry audit through four real Hermite layers."""

from __future__ import annotations

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.rings import ring


R, alpha, b = ring("alpha,b", QQ)
N = 6


def zero():
    return [R.zero] * (N + 1)


def const(c):
    z = zero(); z[0] = c; return z


def mono(k, c):
    z = zero(); z[k] = c; return z


def add(f, g):
    return [x + y for x, y in zip(f, g)]


def neg(f):
    return [-x for x in f]


def mul(f, g):
    h = zero()
    for i, x in enumerate(f):
        for j, y in enumerate(g[:N + 1 - i]):
            h[i + j] += x * y
    return h


def scale(f, c):
    return [c * x for x in f]


def valuation(f):
    return next((i for i, x in enumerate(f) if x), N + 1)


def primitive_shift(f, v):
    return f[v:] + [R.zero] * v


def mm(A, B):
    return [[add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j]))
             for j in range(2)] for i in range(2)]


def mv(A, x):
    return [add(mul(A[i][0], x[0]), mul(A[i][1], x[1]))
            for i in range(2)]


def det(x, y):
    return add(mul(x[0], y[1]), neg(mul(x[1], y[0])))


def adj(P):
    return [[P[1][1], neg(P[0][1])],
            [neg(P[1][0]), P[0][0]]]


def left_spectral(P, z):
    return [[scale(P[0][0], z), scale(P[0][1], z - 1)],
            [scale(P[1][0], z), scale(P[1][1], z - 1)]]


def initial(x):
    # This is the positive normalization (b-1)S_1 of Note 1767.
    return [[const((b - 1) * x + 1), const(-1)],
            [const(b), const((b - 1) * x - b)]]


def build():
    values = {(r, e): initial(r * alpha + e)
              for r in range(1, 5) for e in (0, 1)}
    determinants = {}
    q_valuations = []
    for r in range(1, 5):
        x = mv(values[r, 0], [const(1), mono(r, 1)])
        y = mv(values[r, 1], [const(1), mono(r, b)])
        determinants[r] = det(x, y)
        if r == 4:
            break
        P = [[x[0], y[0]], [x[1], y[1]]]
        A = adj(P)
        probe = mm(left_spectral(P, R.one), A)
        v = min(valuation(f) for row in probe for f in row)
        q_valuations.append(v)
        for future in range(r + 1, 5):
            for e in (0, 1):
                z = (future - r) * alpha + e
                Q = mm(left_spectral(P, z), A)
                Q = [[primitive_shift(f, v) for f in row] for row in Q]
                values[future, e] = mm(Q, values[future, e])
    return determinants, q_valuations


def check():
    H, qv = build()
    assert qv == [0, 0, 2]
    assert [valuation(H[r]) for r in range(1, 5)] == [0, 1, 3, 6]

    q = b - 1
    A = q * (alpha + 1) ** 2 + 4 * alpha
    B = q * (alpha + 1) ** 2 * (2 * alpha + 1) ** 2 \
        + 12 * alpha * (2 * alpha ** 2 + 1)
    leading = {
        1: -b * q,
        2: alpha ** 2 * b ** 2 * q ** 4 * A,
        3: -alpha ** 6 * b ** 7 * (alpha - 1) ** 2
           * (alpha + 1) ** 2 * q ** 12 * A,
        4: 4 * alpha ** 20 * b ** 20 * (alpha - 1) ** 4
           * (alpha + 1) ** 4 * q ** 36 * A ** 4 * B,
    }
    for r, expected in leading.items():
        assert H[r][valuation(H[r])] == expected

    # The first true collision in layer two is weight two (U_1^2 versus U_2).
    P2 = (alpha ** 2 * (alpha + 1) ** 2 * q ** 3
          + 2 * (2 * alpha + 1) * ((alpha - 1) ** 2 + 2) * q ** 2
          + 6 * (-alpha ** 2 + 4 * alpha + 1) * q
          + 16 * alpha)
    assert H[2][2] == -alpha ** 2 * b * q ** 4 * P2

    # Positivity certificates for the new factors A and B.
    aa, qq = sp.symbols("alpha q", positive=True)
    assert sp.expand(A.as_expr().subs({alpha.as_expr(): aa,
                                      b.as_expr(): qq + 1})
                     - (qq * (aa + 1) ** 2 + 4 * aa)) == 0
    assert sp.expand(B.as_expr().subs({alpha.as_expr(): aa,
                                      b.as_expr(): qq + 1})
                     - (qq * (aa + 1) ** 2 * (2 * aa + 1) ** 2
                        + 12 * aa * (2 * aa ** 2 + 1))) == 0


if __name__ == "__main__":
    check()
    print("PASS: exact diagonal grouped carries reconstructed through layer four")
    print("VALUATIONS: 0,1,3,6 = binomial(s,2)")
    print("SIGNS: primitive leading terms have sign (-1)^s for alpha>0,b>1")
    print("STATUS: the all-depth triangular-leading recurrence remains conjectural")
