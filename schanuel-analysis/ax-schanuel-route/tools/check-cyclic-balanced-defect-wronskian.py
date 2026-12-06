#!/usr/bin/env python3
"""Check a balanced Wronskian for a proper translation-stable submodule."""

from __future__ import annotations

import sympy as sp


def wronskian(functions, variable):
    return sp.Matrix(
        [[sp.diff(function, variable, order) for function in functions]
         for order in range(len(functions))]
    )


def audit():
    t, z, u = sp.symbols("t z u", nonzero=True)

    unbalanced_functions = [sp.Integer(1), z + t, u * sp.exp(t)]
    unbalanced = sp.simplify(wronskian(unbalanced_functions, t).det())
    assert unbalanced == u * sp.exp(t)
    assert unbalanced.subs(t, 0) == u

    balanced_functions = [sp.exp(-t) / u, sp.Integer(1), z + t, u * sp.exp(t)]
    balanced = sp.simplify(wronskian(balanced_functions, t).det())
    assert balanced != 0
    assert z not in balanced.free_symbols
    assert u not in balanced.free_symbols
    assert balanced.is_Integer

    at_identity = sp.simplify(balanced.subs({z: 0, u: 1}))
    assert balanced == at_identity

    return {
        "unbalanced_basis": ["1", "x", "y"],
        "unbalanced_determinant_along_leaf": str(unbalanced),
        "unbalanced_determinant_at_basepoint": str(unbalanced.subs(t, 0)),
        "determinant_character": "u",
        "balancing_character": "y^-1",
        "balanced_basis": ["y^-1", "1", "x", "y"],
        "balanced_determinant": str(balanced),
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: cyclic translation closure has a constant balanced defect Wronskian")
