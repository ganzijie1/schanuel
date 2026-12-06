#!/usr/bin/env python3
"""Check the 2D cascade kernel, its negative minor, and Hankel tail."""

from __future__ import annotations

import argparse
import math

import sympy as sp


def cascade_entry(source, target):
    u, d = source
    U, D = target
    q = U - u
    shift = D - d
    if q < 0:
        return sp.Rational(0)
    if q == 0:
        return sp.Rational(int(shift == 0))
    ell = shift - q + 1
    if not 1 <= ell <= q + 1:
        return sp.Rational(0)
    return sp.binomial(q + ell, q - ell + 1) / sp.factorial(ell)


def audit(size: int) -> None:
    # Smallest negative causal minor.
    rows = [(0, 0), (0, 1)]
    columns = [(0, 1), (1, 1)]
    bad = sp.Matrix([[cascade_entry(x, y) for y in columns] for x in rows])
    assert bad == sp.Matrix([[0, 2], [1, 0]])
    assert bad.det() == -2

    # Every principal finite box is unit upper triangular in (u,d) order.
    labels = [(u, d) for u in range(size) for d in range(size)]
    principal = sp.Matrix([
        [cascade_entry(x, y) for y in labels] for x in labels
    ])
    assert principal.det() == 1
    assert all(principal[i, j] == 0
               for i in range(len(labels)) for j in range(i))

    # Cone-coordinate coefficient identity.
    for a in range(size):
        for b in range(size):
            q = a + b
            ell = a + 1
            direct = (sp.Rational(1) if q == 0 else
                      sp.binomial(q + ell, q - ell + 1) / sp.factorial(ell))
            cone = sp.binomial(2*a + b + 1, b) / sp.factorial(a + 1)
            assert direct == cone

    # Exact scalar factorization.
    t, w = sp.symbols("t w")
    z = w / (1 + t*w)
    phi = (sp.exp(t*w**2) - 1) / t
    x, y = t*w, t*w**2
    tail = (sp.exp(y) - 1) / y
    assert sp.simplify(phi / z**2 - (1 + x)**2 * tail) == 0

    # Reciprocal-factorial Hankel formula.
    for h in range(1, size + 1):
        for r in range(size):
            hankel = sp.Matrix(h, h, lambda i, j:
                               sp.Rational(1, sp.factorial(i + j + r)))
            expected = (
                (-1)**(h*(h-1)//2)
                * sp.prod(sp.factorial(i) for i in range(h))
                / sp.prod(sp.factorial(r + h + i - 1) for i in range(h))
            )
            assert hankel.det() == expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=7)
    args = parser.parse_args()
    audit(args.size)
    print("PASS: causal kernel is unitriangular but has a -2 minor; Hankel formula holds")
