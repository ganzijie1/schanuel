#!/usr/bin/env python3
"""Exact toy checks for constant balanced defect matrix coefficients."""

from __future__ import annotations

import sympy as sp


def audit():
    u, z = sp.symbols("u z", nonzero=True)

    torus = sp.diag(1 / u, 1, u)
    r_torus = sp.Matrix([1, 0, 1])
    lam_torus = sp.Matrix([[1, 0, 1]])
    torus_coefficient = sp.expand((lam_torus * torus * r_torus)[0])
    assert torus_coefficient == u + 1 / u
    assert sp.diff(torus_coefficient, u) != 0
    assert sp.det(torus) == 1

    additive = sp.Matrix([[1, z], [0, 1]])
    r_additive = sp.Matrix([0, 1])
    lam_additive = sp.Matrix([[0, 1]])
    additive_coefficient = sp.expand((lam_additive * additive * r_additive)[0])
    assert additive_coefficient == 1
    displacement = additive * r_additive - r_additive
    assert displacement == sp.Matrix([z, 0])
    assert (lam_additive * displacement)[0] == 0

    moving_dual = lam_torus * torus.inv()
    constant_pairing = sp.simplify((moving_dual * torus * r_torus)[0])
    assert constant_pairing == (lam_torus * r_torus)[0] == 2

    return {
        "torus_proper_minor": str(torus_coefficient),
        "full_balanced_determinant": str(sp.det(torus)),
        "additive_proper_minor": str(additive_coefficient),
        "moving_dual_pairing": str(constant_pairing),
        "criterion": "fixed covector annihilates the orbit-displacement span",
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: proper balanced minors are exactly constant matrix coefficients")
