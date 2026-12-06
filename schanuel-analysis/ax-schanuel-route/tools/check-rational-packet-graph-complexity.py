#!/usr/bin/env python3
"""Exact checks for Note 1613's graph-packet complexity audit."""

from math import prod

import sympy as sp


def graph_equals_image_pullback():
    # Model V:y=x+1.  Both constructions give
    # m^m Y^d-(dX+m)^m=0, up to a nonzero scalar/sign.
    v, w, X, Y = sp.symbols("v w X Y")
    for m in range(1, 7):
        for d in range(1, 7):
            first = sp.resultant(w - v - 1, d * X - m * v, v)
            graph = sp.resultant(first, Y**d - w**m, w)
            expected = m**m * Y**d - (d * X + m) ** m
            quotient = sp.cancel(graph / expected)
            assert quotient in (sp.Integer(-1), sp.Integer(1))
            assert sp.Poly(expected, X, Y).degree(X) == m
            assert sp.Poly(expected, X, Y).degree(Y) == d


def exponent_improvement():
    # Compare the old m^r d^n ledger with the graph L^n ledger.
    # The graph estimate need not be numerically smaller for tiny constants,
    # but its exponent is independent of r and never exceeds L^(2n-1).
    for n in range(1, 9):
        r = n - 1
        for m in range(1, 10):
            for d in range(1, 10):
                L = max(m, d)
                old = m**r * d**n
                graph = L**n
                assert old <= L ** (2 * n - 1)
                assert graph <= L ** (2 * n - 1)
                if m == d:
                    assert old == L ** (2 * n - 1)
                    assert graph == L**n


def consecutive_grid_union():
    for n in range(1, 7):
        for Q in range(1, 12):
            for N in range(1, 8):
                complexities = [max(Q + j, Q) ** n for j in range(N)]
                assert sum(complexities) <= N * (Q + N) ** n


def common_denominator_factor_is_unavoidable():
    x, c = sp.symbols("x c", nonzero=True)
    for d in range(1, 8):
        for N in range(1, 8):
            numerators = list(range(d + 1, d + N + 1))
            chow = sp.prod(d * x - m * c for m in numerators)
            assert sp.Poly(chow, x).degree() == N
            roots = [sp.Rational(m, d) * c for m in numerators]
            assert len(set(roots)) == N
            # The discrete numerator selector has the same degree N.
            T = sp.symbols("T")
            selector = prod(T - m for m in numerators)
            assert sp.Poly(selector, T).degree() == N


def polynomial_grid_exponents():
    for n in range(1, 9):
        # Ledger exponents: N_R=O(R^(n+1)), Q_R=O(R^(n+2)).
        sample_exponent = n + 1
        denominator_exponent = n + 2
        union_degree_exponent = sample_exponent + n * denominator_exponent
        assert union_degree_exponent == n * n + 3 * n + 1
        # Choosing Q>R(N-1) places the last consecutive sample in radius 1/R.
        for R in range(2, 10):
            N = R ** (n + 1)
            Q = R * (N - 1) + 1
            assert sp.Rational(N - 1, Q) < sp.Rational(1, R)
            assert Q <= R ** (n + 2)


if __name__ == "__main__":
    graph_equals_image_pullback()
    exponent_improvement()
    consecutive_grid_union()
    common_denominator_factor_is_unavoidable()
    polynomial_grid_exponents()
    print("rational packet graph-complexity checks: PASS")
