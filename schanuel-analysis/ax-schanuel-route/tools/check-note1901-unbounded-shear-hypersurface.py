#!/usr/bin/env python3
"""Exact checks for Note 1901's shear theorem and codimension-two model."""

from __future__ import annotations

import sympy as sp


def total_degree(expr: sp.Expr, *variables: sp.Symbol) -> int:
    return int(sp.Poly(sp.expand(expr), *variables).total_degree())


def check_hypersurface_round_trip() -> None:
    x, y, z1, z2 = sp.symbols("x y z1 z2")
    for q in range(1, 9):
        f = x + y - 1
        target = z1 + z2 ** (q + 1) - z2**q
        pulled = sp.expand(target.subs({z1: x * y**q, z2: y}))
        assert sp.expand(pulled - y**q * f) == 0
        assert total_degree(target, z1, z2) == q + 1
        # Removing the Laurent unit y^q recovers a degree-one equation.
        assert sp.cancel(pulled / y**q - f) == 0
        assert sorted(sp.Poly(f, x, y).coeffs()) == sorted(
            sp.Poly(target, z1, z2).coeffs()
        )


def check_unimodular_generator_counterexample() -> None:
    x, y = sp.symbols("x y")
    a, b = sp.symbols("a b")
    f, g = x - a, y - b

    for q in range(1, 8):
        t = x**q
        h1 = sp.expand(t * f + (t**2 + 1) * g)
        h2 = sp.expand(f + t * g)

        # M=[[t,t^2+1],[1,t]], det(M)=-1 and
        # M^{-1}=[[-t,t^2+1],[1,-t]].
        recovered_f = sp.expand(-t * h1 + (t**2 + 1) * h2)
        recovered_g = sp.expand(h1 - t * h2)
        assert sp.expand(recovered_f - f) == 0
        assert sp.expand(recovered_g - g) == 0

        assert total_degree(h1, x, y) == 2 * q + 1
        assert total_degree(h2, x, y) == q + 1

        numeric_h1 = sp.Poly(h1.subs({a: 2, b: 3}), x, y)
        numeric_h2 = sp.Poly(h2.subs({a: 2, b: 3}), x, y)
        assert max(abs(int(c)) for c in numeric_h1.coeffs()) <= 3
        assert max(abs(int(c)) for c in numeric_h2.coeffs()) <= 3


def check_moving_height_ledger() -> None:
    x, y = sp.symbols("x y")
    for r, q in [(2, 5), (3, 9), (5, 16)]:
        f, g = x - 2**r, y - 3**r
        t = x**q
        h1 = sp.expand(t * f + (t**2 + 1) * g)
        h2 = sp.expand(f + t * g)
        assert h1.subs({x: 2**r, y: 3**r}) == 0
        assert h2.subs({x: 2**r, y: 3**r}) == 0
        assert total_degree(h1, x, y) * total_degree(h2, x, y) == (
            2 * q + 1
        ) * (q + 1)
        max_coeff = max(
            max(abs(int(c)) for c in sp.Poly(h1, x, y).coeffs()),
            max(abs(int(c)) for c in sp.Poly(h2, x, y).coeffs()),
        )
        assert max_coeff == 3**r


def main() -> None:
    check_hypersurface_round_trip()
    check_unimodular_generator_counterexample()
    check_moving_height_ledger()
    print("Note 1901 unbounded-shear checks: PASS")


if __name__ == "__main__":
    main()

