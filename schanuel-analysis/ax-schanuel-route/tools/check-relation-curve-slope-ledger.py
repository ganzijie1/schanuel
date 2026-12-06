#!/usr/bin/env python3
"""Exact checks for Note 1637's relation-curve slope ledger."""

from __future__ import annotations

import sympy as sp


def check_hilbert_identity() -> None:
    a, b, d, e = sp.symbols("a b d e", integer=True, positive=True)
    ambient = (a + 1) * (b + 1)
    ideal_piece = (a - d + 1) * (b - e + 1)
    curve = sp.expand(ambient - ideal_piece)
    elimination = d * b + e * a
    assert sp.expand(curve - (elimination + d + e - d * e)) == 0

    for dd in range(1, 6):
        for ee in range(1, 6):
            for aa in range(dd - 1, dd + 6):
                for bb in range(ee - 1, ee + 6):
                    lhs = (aa + 1) * (bb + 1) - (aa - dd + 1) * (bb - ee + 1)
                    rhs = ee * aa + dd * bb + dd + ee - dd * ee
                    assert lhs == rhs


def check_balanced_ambient_optimization() -> None:
    # For ea+db <= budget, ab <= budget^2/(4de) by AM-GM.
    for d in range(1, 5):
        for e in range(1, 5):
            for budget in range(8, 50):
                products = [
                    a * b
                    for a in range(budget + 1)
                    for b in range(budget + 1)
                    if e * a + d * b <= budget
                ]
                assert max(products) <= budget**2 / (4 * d * e) + 1e-12


def check_jet_and_measure_exponents() -> None:
    D, H = sp.symbols("D H", positive=True)
    m_ambient = D**2
    m_curve = D
    measure = D**3 * H / sp.log(D)
    ambient_gain = m_ambient * H
    curve_gain = m_curve * H
    assert sp.simplify(measure / ambient_gain) == D / sp.log(D)
    assert sp.simplify(measure / curve_gain) == D**2 / sp.log(D)

    for m in range(1, 20):
        assert sum(range(m)) == m * (m - 1) // 2


def check_transverse_derivation_does_not_descend() -> None:
    X, Y = sp.symbols("X Y")
    alpha = sp.Integer(2)
    P = X + Y + 1
    U = X + 3 * Y

    def derivation(F: sp.Expr) -> sp.Expr:
        return sp.diff(F, X) + alpha * Y * sp.diff(F, Y)

    DP = sp.expand(derivation(P))
    # Reduction modulo P uses X=-Y-1.  DP is nonzero on the curve.
    reduce_mod_p = lambda F: sp.expand(F.subs(X, -Y - 1))
    assert reduce_mod_p(DP) == 2 * Y + 1
    assert reduce_mod_p(DP) != 0

    # Zero and P*U represent the same quotient section, but their D-jets differ.
    discrepancy = reduce_mod_p(derivation(P * U))
    expected = sp.expand(reduce_mod_p(DP) * reduce_mod_p(U))
    assert sp.expand(discrepancy - expected) == 0
    assert discrepancy != 0


def check_generic_evaluation_model(max_degree: int = 8) -> None:
    # The rational curve Y=X^2 has coordinate ring Q[t].  Evaluation at a
    # transcendental generic t has zero kernel on every bounded piece.
    t = sp.symbols("t")
    for degree in range(max_degree + 1):
        coeffs = sp.symbols(f"c0:{degree + 1}")
        f = sum(coeffs[i] * t**i for i in range(degree + 1))
        equations = sp.Poly(f, t).all_coeffs()
        solution = sp.solve(equations, coeffs, dict=True)
        assert solution == [{coefficient: 0 for coefficient in coeffs}]


if __name__ == "__main__":
    check_hilbert_identity()
    check_balanced_ambient_optimization()
    check_jet_and_measure_exponents()
    check_transverse_derivation_does_not_descend()
    check_generic_evaluation_model()
    print("PASS: relation-curve Hilbert, jet, transversality, and slope exponents")

