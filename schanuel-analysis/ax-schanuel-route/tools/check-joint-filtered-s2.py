#!/usr/bin/env python3
"""Check the first two equations of the joint slope recursion at s=2."""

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
    s, B, lam = 2, 11, 2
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

    source = [(2, 0, 0), (2, 2, 0), (1, 0, 1),
              (1, 1, 1), (0, 0, 1), (0, 0, 2)]
    x = sp.Matrix([-1, 1, -2, -2, 1, 1])

    P1, cols1 = diagonal(lam - 1)
    first_forcing = excess(source, 1, range(B - (lam - 1))) * x
    y1 = solve(P1, -first_forcing)
    assert P1 * y1 + first_forcing == sp.zeros(B - (lam - 1), 1)

    second_forcing = (
        excess(source, 2, range(B - (lam - 2))) * x
        + excess(cols1, 1, range(B - (lam - 2))) * y1)
    P0, cols0 = diagonal(lam - 2)
    assert P0.row_join(-second_forcing).rank() == P0.rank()
    y0 = solve(P0, -second_forcing)
    assert P0 * y0 + second_forcing == sp.zeros(B - (lam - 2), 1)

    max_activation = max(
        [k[0] + k[2] for k, value in zip(cols1, y1) if value]
        + [k[0] + k[2] for k, value in zip(cols0, y0) if value])
    print("PASS: s=2 joint recursion closes through j=2")
    print("first_step_max_activation=", max_activation)
    print("second_step_rank=", P0.rank())


if __name__ == "__main__":
    main()
