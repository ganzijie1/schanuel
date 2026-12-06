#!/usr/bin/env python3
"""Symbolic audit of the adjoint and Laguerre identities in Note 1938."""

import sympy as sp


def audit():
    y = sp.symbols("y", positive=True)
    q = sp.symbols("q", integer=True, positive=True)
    j = sp.symbols("j", integer=True, positive=True)
    v = sp.exp(-y) * y ** (j - q)

    for m in range(7):
        lhs = sp.expand_func((-1) ** m * y**m * sp.diff(v, y, m))
        rhs = (-1) ** m * v * sp.factorial(m) * sp.assoc_laguerre(
            m, j - q - m, y
        )
        assert sp.simplify(lhs - rhs) == 0

    w = sp.exp(-y) * y ** (-q)
    for m in range(1, 7):
        # v0'=-w, so this audits the transferred border derivatives.
        lhs = (-1) ** (m + 1) * y**m * sp.diff(w, y, m - 1)
        rhs = (-1) ** (m + 1) * y * w * sp.factorial(m - 1) * sp.assoc_laguerre(
            m - 1, -q - m + 1, y
        )
        assert sp.simplify(sp.expand_func(lhs - rhs)) == 0

    # Formal Euler-factor identity on monomials is enough to audit (1.1).
    z = sp.symbols("z")
    for m in range(7):
        left = sp.prod(-z + i for i in range(m))
        right = (-1) ** m * sp.prod(z - i for i in range(m))
        assert sp.expand(left - right) == 0


if __name__ == "__main__":
    audit()
    print("Note 1938 adjoint Christoffel pencil: PASS")
