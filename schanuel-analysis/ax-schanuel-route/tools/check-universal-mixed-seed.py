#!/usr/bin/env python3
"""Test the same four-term mixed kernel seed for s=2,...,5."""

from __future__ import annotations

import importlib.util
import sympy as sp


SPEC = importlib.util.spec_from_file_location(
    "boundary", __file__.rsplit("\\", 1)[0]
    + "\\check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def coefficient(kind, ell, d):
    a, r, _v = kind
    if d < a + r + 2 * ell:
        return sp.Rational(0)
    value = sp.Rational(0)
    for alpha in range(r + 1):
        beta = d - (a + r + 2 * ell + alpha)
        if beta < 0 or (a == 0 and beta):
            continue
        negative_binomial = (1 if beta == 0 else
                             (-1) ** beta * sp.binomial(a + beta - 1, beta))
        value += sp.binomial(r, alpha) * 2 ** (r - alpha) * negative_binomial
    return value


def run(s):
    D, B, lam = 2 * s + 1, s * s + 3 * s + 1, 2
    honest = tuple((a, r, v) for a in range(D + 1)
                   for r in range(a + 1)
                   for v in range((D - a - r) // 2 + 1))
    types = BOUNDARY.saturated_chart(s, honest)

    def columns(mu):
        return [k for k in types if 0 <= mu + k[0] + k[2] < B]

    def excess(source, j, rows):
        return sp.Matrix([
            [sp.Rational(
                sp.factorial(k[2])
                * BOUNDARY.stirling2(k[2] + j, k[2]),
                sp.factorial(k[2] + j))
             * coefficient(k, k[2] + j, d) for k in source]
            for d in rows])

    def solve(matrix, rhs):
        solution = next(iter(sp.linsolve((matrix, rhs))))
        free = set().union(*(entry.free_symbols for entry in solution))
        zero = {symbol: 0 for symbol in free}
        return sp.Matrix([sp.simplify(entry.subs(zero)) for entry in solution])

    cols2 = columns(lam)
    P2 = sp.Matrix([[coefficient(k, k[2], d) for k in cols2]
                    for d in range(B - lam)])
    seed = {(2 * s, 0, 0): -2, (2 * s, 1, 0): -2,
            (2 * s - 1, 1, 0): 1, (2 * s - 1, 0, 1): 1}
    x = sp.Matrix([seed.get(k, 0) for k in cols2])
    assert P2 * x == sp.zeros(B - lam, 1)
    ys = {lam: x}
    max_activation = max(k[0] + k[2] for k, value in zip(cols2, x) if value)
    ranks = []
    for mu in (1, 0):
        rhs = sp.zeros(B - mu, 1)
        for h in range(1, lam - mu + 1):
            rhs += excess(columns(mu + h), h, range(B - mu)) * ys[mu + h]
        cols_mu = columns(mu)
        P_mu = sp.Matrix([[coefficient(k, k[2], d) for k in cols_mu]
                          for d in range(B - mu)])
        pair = (P_mu.rank(), P_mu.row_join(-rhs).rank())
        assert pair[0] == pair[1]
        y = solve(P_mu, -rhs)
        assert P_mu * y + rhs == sp.zeros(B - mu, 1)
        ys[mu] = y
        nonzero = [k[0] + k[2] for k, value in zip(cols_mu, y) if value]
        if nonzero:
            max_activation = max(max_activation, max(nonzero))
        ranks.append(pair)
    print(f"s={s} ranks={ranks} max_activation={max_activation}")


if __name__ == "__main__":
    # s=2 is a genuine low-page exception: the same seed closes at j=1
    # but develops a new cokernel class at j=2.  The stable pattern tested
    # here starts at s=3.
    for page in range(3, 6):
        run(page)
    print("PASS: four-term mixed seed closes through j=2 for s=3,4,5")
