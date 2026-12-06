#!/usr/bin/env python3
"""Explore diagonally grouped row carries through depth four."""

from __future__ import annotations

import sympy as s
from sympy.polys.domains import QQ
from sympy.polys.rings import ring


R, a, b = ring("alpha,b", QQ)


def zero(n):
    return [R.zero] * (n + 1)


def const(x, n):
    out = zero(n)
    out[0] = x
    return out


def monomial(k, x, n):
    out = zero(n)
    if k <= n:
        out[k] = x
    return out


def add(x, y):
    return [u + v for u, v in zip(x, y)]


def neg(x):
    return [-u for u in x]


def mul(x, y):
    n = len(x) - 1
    out = zero(n)
    for i, u in enumerate(x):
        if u == 0:
            continue
        for j, v in enumerate(y[: n + 1 - i]):
            if v != 0:
                out[i + j] += u * v
    return out


def scale(x, c):
    return [c * u for u in x]


def valuation(x):
    return next((i for i, u in enumerate(x) if u != 0), len(x))


def shift_down(x, amount):
    return x[amount:] + [R.zero] * amount


def matmul(A, B):
    return [[add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j]))
             for j in range(2)] for i in range(2)]


def matvec(A, v):
    return [add(mul(A[i][0], v[0]), mul(A[i][1], v[1]))
            for i in range(2)]


def detcols(x, y):
    return add(mul(x[0], y[1]), neg(mul(x[1], y[0])))


def adj(P):
    return [[P[1][1], neg(P[0][1])],
            [neg(P[1][0]), P[0][0]]]


def diag_left(P, d0, d1):
    return [[scale(P[0][0], d0), scale(P[0][1], d1)],
            [scale(P[1][0], d0), scale(P[1][1], d1)]]


def initial_S(x, n):
    # Positive scalar normalization (b-1)S_1 removes all denominators.
    return [[const((b - 1) * x + 1, n), const(-1, n)],
            [const(b, n), const((b - 1) * x - b, n)]]


def terminal_columns(S0, S1, row, n):
    return (matvec(S0, [const(1, n), monomial(row, 1, n)]),
            matvec(S1, [const(1, n), monomial(row, b, n)]))


def run(depth=4, truncation=7):
    n = truncation
    values = {}
    for row in range(1, depth + 1):
        for eps in (0, 1):
            values[row, eps] = initial_S(row * a + eps, n)

    carries = {}
    for row in range(1, depth + 1):
        p0, p1 = terminal_columns(values[row, 0], values[row, 1], row, n)
        delta = detcols(p0, p1)
        carries[row] = delta[row]
        print("row", row, "valuation coefficients", flush=True)
        for k in range(n + 1):
            if delta[k] == 0:
                continue
            print(" ", k, s.factor(delta[k].as_expr()))
        if row == depth:
            break
        P = [[p0[0], p1[0]], [p0[1], p1[1]]]
        Padj = adj(P)
        # Fraction-free Qhat can have a common diagonal monomial.  Remove it:
        # it is a positive scalar gauge at Theta>0 and otherwise makes the
        # apparent valuations double at every row.
        probe = matmul(diag_left(P, R.one, R.zero), Padj)
        qval = min(valuation(entry) for line in probe for entry in line)
        print("  primitive Q theta valuation", qval, flush=True)
        for future in range(row + 1, depth + 1):
            for eps in (0, 1):
                z = (future - row) * a + eps
                Q = matmul(diag_left(P, z, z - 1), Padj)
                Q = [[shift_down(entry, qval) for entry in line] for line in Q]
                values[future, eps] = matmul(Q, values[future, eps])
        nxt = values[row + 1, 0]
        print("  next S entry valuations",
              [[valuation(entry) for entry in line] for line in nxt], flush=True)
    print("GROUPED FIRST CARRIES", flush=True)
    for row, coeff in carries.items():
        print(row, s.factor(coeff.as_expr()))


if __name__ == "__main__":
    run()
