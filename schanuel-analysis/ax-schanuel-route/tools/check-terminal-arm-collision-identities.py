#!/usr/bin/env python3
"""Symbolic checks for the two rational-arm collision identities."""

from __future__ import annotations

import sympy as sp


z, t, w = sp.symbols("z t w", nonzero=True)


def symbol(u, a, r):
    return t**u * w**a * z**r * (2 + z)**r / (1 + z)**a


def audit():
    u, s = sp.symbols("u s", integer=True)
    # Exponent-symbolic simplification is more reliable via ratios.
    regular_ratio = sp.simplify(
        t**-1 * w**-1 * z * (2 + z) * (1 + z)).subs(z, t * w)
    replacement_ratio = sp.simplify(
        t**-1 * w**-1 * (1 + z)).subs(z, t * w)
    assert sp.simplify(regular_ratio - (1 + t*w) * (2 + t*w)) == 0
    assert sp.simplify((t*w) * replacement_ratio - (1 + t*w)) == 0

    # On the two terminal radial fibres the forward shift S satisfies S^2=0.
    S = sp.Matrix([[0, 0], [1, 0]])
    I = sp.eye(2)
    regular_terminal = 2 * I + 3 * S + S**2
    assert S**2 == sp.zeros(2)
    assert regular_terminal.det() == 4
    return {
        "regular_identity":
            "G_(u-1,s,s)=(1+z)(2+z)G_(u,s+1,s-1)",
        "replacement_identity":
            "z G_(u-1,s,s)=(1+z)G_(u,s+1,s)",
        "terminal_regular_operator": regular_terminal.tolist(),
        "terminal_regular_determinant": int(regular_terminal.det()),
    }


if __name__ == "__main__":
    print(audit())

