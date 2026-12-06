from __future__ import annotations

import itertools
import sympy as sp


def available(T, r):
    q = (T - 1) // r
    return r * (r - q - 1)


def check_boundary():
    assert 5 * 5 > 2 * 12
    assert available(12, 5) == 10 < 12
    for T, r in [(5, 4), (8, 5), (12, 6), (20, 8)]:
        assert available(T, r) >= T


def check_unique_subsets_and_coefficient(T=5, r=4):
    alpha, b = sp.Rational(9, 5), sp.Integer(2)
    box = [(i, j) for j in range(r) for i in range(r)]
    for ell in range(1, T + 1):
        L = box[:ell]
        q = L[-1][1]
        H = [(i, j) for i, j in box if j > q][:T]
        assert len(H) == T
        chosen = L + H
        weights = []
        for subset in itertools.combinations(range(T + ell), ell):
            weights.append((sum(chosen[k][1] for k in subset), subset))
        minimum = min(w for w, _ in weights)
        minimizers = [s for w, s in weights if w == minimum]
        assert minimizers == [tuple(range(ell))]

        betaL = [sp.Rational(i) + alpha*j for i, j in L]
        betaH = [sp.Rational(i) + alpha*j for i, j in H]
        lower = sp.Matrix([
            [b**i * (sp.Rational(i) + alpha*j)**t for i, j in L]
            for t in range(ell)
        ]).det()
        upper = sp.Matrix([
            [(sp.Rational(i) + alpha*j)**t for i, j in H]
            for t in range(T)
        ]).det()
        vandL = sp.prod(betaL[v] - betaL[u]
                        for u in range(ell) for v in range(u+1, ell))
        vandH = sp.prod(betaH[v] - betaH[u]
                        for u in range(T) for v in range(u+1, T))
        assert sp.simplify(lower - sp.prod(b**i for i, _ in L) * vandL) == 0
        assert sp.simplify(upper - vandH) == 0
        assert lower * upper != 0


def check_exponents(T=20, r=8):
    levels = sorted(j for j in range(r) for _ in range(r))
    exponents = [0] * T + levels[:T]
    assert exponents[-1] == (T - 1) // r
    for ell in range(1, T + 1):
        assert sum(exponents[:T+ell]) == sum(levels[:ell])


if __name__ == "__main__":
    check_boundary()
    check_unique_subsets_and_coefficient()
    check_exponents()
    print("full-box separated-minor Smith checks passed")
