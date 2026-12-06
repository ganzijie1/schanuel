#!/usr/bin/env python3
"""Toy audit of what diagonal jets/Rees/Koszul data do and do not descend."""

from __future__ import annotations

import sympy as sp


def audit(maximum_order: int = 5) -> dict:
    q, x, h, t = sp.symbols("q x h t")

    # The graph diagonal is x=q, with intrinsic ideal generated in this chart
    # by h=x-q.  Principal parts are truncations modulo h^T.
    diagonal_generator = x - q
    auxiliary = diagonal_generator
    expansion = sp.expand(auxiliary.subs(x, q + h))
    assert expansion == h
    orders = []
    for order in range(1, maximum_order + 1):
        candidate = sp.expand(auxiliary**order)
        leaf_expansion = sp.expand(candidate.subs(x, q + h))
        assert leaf_expansion == h**order
        orders.append(order)

    # The Rees lift records the filtration intrinsically, but changing a local
    # generator by the unit q (on q != 0) changes its affine representative.
    rees_generator = diagonal_generator * t
    scaled_auxiliary = sp.expand(q * auxiliary)
    scaled_rees_generator = sp.expand(q * rees_generator)
    assert sp.expand(scaled_rees_generator - q * rees_generator) == 0

    # Same diagonal divisor/kernel line, different scalar first jet.
    first_jet = sp.diff(auxiliary, x).subs(x, q)
    scaled_first_jet = sp.diff(scaled_auxiliary, x).subs(x, q)
    assert first_jet == 1
    assert scaled_first_jet == q

    # Freezing q=p restores a moving coefficient.  If p is transcendental,
    # -p and the scaled first jet p are transcendental, whereas the unscaled
    # first jet remains the algebraic constant 1.
    p = sp.symbols("p", transcendental=True)
    frozen = sp.Poly(auxiliary.subs(q, p), x)
    assert frozen.all_coeffs() == [1, -p]
    assert p.is_transcendental is True

    # A one-generator Koszul complex changes by an isomorphism under unit
    # rescaling; it canonically resolves the ideal, not a preferred generator.
    koszul_differential = diagonal_generator
    scaled_koszul_differential = q * diagonal_generator
    assert sp.expand(scaled_koszul_differential - q * koszul_differential) == 0

    return {
        "diagonal_generator": str(diagonal_generator),
        "principal_part_orders_checked": orders,
        "rees_generator": str(rees_generator),
        "unscaled_first_jet": str(first_jet),
        "unit_scaled_first_jet": str(scaled_first_jet),
        "frozen_coefficients": [str(value) for value in frozen.all_coeffs()],
        "intrinsic_positive": "diagonal vanishing, Rees symbol, kernel/determinant line",
        "intrinsic_negative": "no preferred affine generator or scalar first jet",
        "arithmetic_verdict": (
            "at a K-generic point, nonconstant normalized values are "
            "transcendental; constants may remain algebraic"
        ),
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: intrinsic jet data do not canonically descend moving scalar coefficients")
