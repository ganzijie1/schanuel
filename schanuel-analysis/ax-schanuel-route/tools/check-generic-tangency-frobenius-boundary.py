#!/usr/bin/env python3
"""Symbolic boundary checks for the generic-tangency/Frobenius argument."""

from __future__ import annotations

import sympy as sp


X, Y, t = sp.symbols("X Y t")


def exponential_derivative(f):
    return sp.diff(f, X) + Y * sp.diff(f, Y)


def special_tangency_counterexample():
    # V: Y=X in G_a x G_m, p=(1,1), D=d/dX+Y d/dY.
    f = Y - X
    Df = sp.expand(exponential_derivative(f))
    assert Df == Y - 1
    assert Df.subs({X: 1, Y: 1}) == 0
    # On V the rank-drop equation is X-1, so p is a special, not generic,
    # point of the irreducible curve.
    restricted_rank_equation = sp.expand(Df.subs(Y, X))
    assert restricted_rank_equation == X - 1
    assert restricted_rank_equation != 0
    # The D-leaf through p is (1+t, exp(t)); it is tangent to V to first
    # order but immediately leaves it.
    leaf_residual = sp.exp(t) - (1 + t)
    series = sp.series(leaf_residual, t, 0, 6).removeO()
    assert series.coeff(t, 0) == 0 and series.coeff(t, 1) == 0
    assert series.coeff(t, 2) == sp.Rational(1, 2)
    return {"V": "Y-X=0", "point": "(1,1)", "D_f": str(Df),
            "D_f_restricted_to_V": str(restricted_rank_equation),
            "leaf_residual_series": str(series),
            "leaf_contained_in_V": False}


def commuting_distribution_check(maximum=5):
    # For D_i=d/dX_i+Y_i d/dY_i, verify pairwise brackets on generic
    # polynomial coordinate functions.  Disjoint variable support makes
    # the symbolic bracket zero.
    xs = sp.symbols(f"x0:{maximum}")
    ys = sp.symbols(f"y0:{maximum}")
    test = sum((i + 1) * xs[i] ** 2 * ys[(i + 1) % maximum]
               for i in range(maximum)) + sp.prod(ys)

    def D(i, value):
        return sp.diff(value, xs[i]) + ys[i] * sp.diff(value, ys[i])

    for i in range(maximum):
        for j in range(maximum):
            assert sp.expand(D(i, D(j, test)) - D(j, D(i, test))) == 0
    return {"rank": maximum, "pairwise_brackets_zero": True}


if __name__ == "__main__":
    print({"nongeneric_tangency": special_tangency_counterexample(),
           "exponential_distribution": commuting_distribution_check()},
          flush=True)
    print("PASS: point tangency can leave V; the exponential distribution is involutive")
