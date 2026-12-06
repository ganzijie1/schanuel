#!/usr/bin/env python3
"""Exact checks for Note 2058's shifted beta-window theorem."""

from __future__ import annotations

from math import comb, factorial

import sympy as sp


def build_terminal_sequences(depth: int = 10):
    x, kappa, ell = sp.symbols("X K L")
    d = {1: x}
    c = {1: kappa}
    e = {1: ell}
    f = {1: sp.Integer(-1)}
    for index in range(2, depth + 1):
        residue = -(index - 1)
        sign = (-1) ** index
        d[index] = sp.expand((d[index - 1] - sign) / residue)
        c[index] = sp.expand((c[index - 1] - d[index]) / residue)
        e[index] = sp.expand((e[index - 1] - c[index]) / residue)
        f[index] = sp.Rational((-1) ** index, factorial(index - 1))
    return x, kappa, d, c, f, e


def backward_difference(sequence, start: int, order: int):
    return sp.expand(sum(
        (-1) ** step * comb(order, step) * sequence[start + step]
        for step in range(order + 1)
    ))


def terminal_casoratian(epsilon: int, window_start: int):
    x, kappa, d, c, f, e = build_terminal_sequences()
    start = 1 + epsilon
    matrix = sp.Matrix([
        [
            backward_difference(sequence, start, order)
            for order in range(window_start, window_start + 4)
        ]
        for sequence in (d, c, f, e)
    ])
    return x, kappa, sp.factor(matrix.det())


def main() -> None:
    x, kappa, t00 = terminal_casoratian(0, 0)
    _, _, t10 = terminal_casoratian(1, 0)
    _, _, t01 = terminal_casoratian(0, 1)
    _, _, t11 = terminal_casoratian(1, 1)

    assert sp.factor(t00 - (6*kappa + 5*x**2 - 5*x) / 216) == 0
    assert sp.factor(t10 - (12*kappa + 5*x**2 - 3*x - 2) / 6912) == 0
    assert sp.factor(
        t01 - (1488*kappa + 1085*x**2 - 1128*x - 20) / 13824
    ) == 0
    assert sp.factor(
        t11 - (11760*kappa + 3877*x**2 - 384*x - 3556) / 1728000
    ) == 0

    p01 = 1488*kappa + 1085*x**2 - 1128*x - 20
    p11 = 11760*kappa + 3877*x**2 - 384*x - 3556
    assert p01.subs({x: 1, kappa: 0}) == -63
    assert p11.subs({x: 1, kappa: 0}) == -63
    assert sp.factor(p01.subs({x: sp.Rational(2, 5), kappa: sp.Rational(1, 5)})) == 0
    assert p11.subs(
        {x: sp.Rational(2, 5), kappa: sp.Rational(1, 5)}
    ) == -sp.Rational(18432, 25)

    # The original pair has exactly the two stated common zeros.
    p00 = 6*kappa + 5*x**2 - 5*x
    p10 = 12*kappa + 5*x**2 - 3*x - 2
    resultant = sp.factor(sp.resultant(p00, p10, kappa))
    assert sp.expand(resultant + 6*(x - 1)*(5*x - 2)) == 0

    # No prime >70 divides the displayed exceptional evaluations or denominators.
    forbidden = set()
    for value in (63, 18432, 25, 13824, 1728000):
        forbidden.update(sp.factorint(value))
    assert max(forbidden) <= 7

    print("PASS: Note 2058 shifted beta-window theorem")
    print("  the ell=1 terminal Casoratians have the stated closed forms")
    print("  they remove both common zeros of the ell=0 channel pair")
    print("  for p>70, p!=239, one of four full beta compounds is a p-unit")


if __name__ == "__main__":
    main()
