from __future__ import annotations

import itertools
import math
import sympy as sp


def kappa_formula(T, r):
    q, a = divmod(T, r)
    return r * q * (q - 1) // 2 + a * q


def check_rearrangement():
    nodes = [0, 0, 1, 1]
    levels = [0, 1, 2, 3]
    brute = min(sum(nodes[a] * levels[p[a]] for a in range(4))
                for p in itertools.permutations(range(4)))
    opposite = sum(a * b for a, b in zip(sorted(nodes), sorted(levels, reverse=True)))
    assert brute == opposite


def check_balanced_formula():
    for r in range(2, 12):
        for T in range(r + 1, r * r // 2 + 1):
            available = [j for j in range(r) for _ in range(r)]
            assert sum(sorted(available)[:T]) == kappa_formula(T, r)
    for r in range(4, 30):
        T = r * r // 3
        k = kappa_formula(T, r)
        assert k >= T * T // (8 * r)


def check_constant_crt_determinant():
    # Two nodes, multiplicity two: Euler jets on 1,X,X^2,X^3.
    x0, x1 = sp.symbols("x0 x1", nonzero=True)
    cols = range(4)
    matrix = sp.Matrix([
        [x0**i for i in cols],
        [i * x0**i for i in cols],
        [x1**i for i in cols],
        [i * x1**i for i in cols],
    ])
    determinant = sp.factor(matrix.det())
    assert determinant != 0
    assert sp.simplify(determinant / (x0 * x1 * (x1 - x0)**4)) in (1, -1)


if __name__ == "__main__":
    check_rearrangement()
    check_balanced_formula()
    check_constant_crt_determinant()
    print("curvilinear CRT theta-torsion checks passed")
