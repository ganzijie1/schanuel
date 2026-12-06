#!/usr/bin/env python3
"""Check two-step joint slope recursion for a genuinely mixed s=3 kernel."""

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


def main():
    s, B, lam = 3, 19, 2
    D = 2 * s + 1
    honest = tuple((a, r, v) for a in range(D + 1)
                   for r in range(a + 1)
                   for v in range((D - a - r) // 2 + 1))
    types = BOUNDARY.saturated_chart(s, honest)

    def columns(mu):
        return [k for k in types if 0 <= mu + k[0] + k[2] < B]

    def diagonal(mu):
        cs = columns(mu)
        return (sp.Matrix([[coefficient(k, k[2], d) for k in cs]
                           for d in range(B - mu)]), cs)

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

    P2, cols2 = diagonal(lam)
    x = P2.nullspace()[0]
    assert any(value and kind[2] > 0 for kind, value in zip(cols2, x))
    assert P2 * x == sp.zeros(B - lam, 1)

    ys = {lam: x}
    max_activation = max(kind[0] + kind[2]
                         for kind, value in zip(cols2, x) if value)
    ranks = []
    for mu in range(lam - 1, -1, -1):
        rhs = sp.zeros(B - mu, 1)
        for h in range(1, lam - mu + 1):
            rhs += excess(columns(mu + h), h, range(B - mu)) * ys[mu + h]
        Pm, cols_m = diagonal(mu)
        rank_pair = (Pm.rank(), Pm.row_join(-rhs).rank())
        ranks.append(rank_pair)
        assert rank_pair[0] == rank_pair[1]
        y = solve(Pm, -rhs)
        assert Pm * y + rhs == sp.zeros(B - mu, 1)
        ys[mu] = y
        nonzero_activation = [kind[0] + kind[2]
                              for kind, value in zip(cols_m, y) if value]
        if nonzero_activation:
            max_activation = max(max_activation, max(nonzero_activation))

    support = [(kind, value) for kind, value in zip(cols2, x) if value]
    print("PASS: s=3 genuinely mixed recursion closes through j=2")
    print("kernel_support=", support)
    print("augmented_ranks=", ranks)
    print("max_activation=", max_activation)


if __name__ == "__main__":
    main()
