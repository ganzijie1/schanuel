#!/usr/bin/env python3
"""Checks for the fixed-relation second-derivation/Gauss--Manin audit."""

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-FIXED-RELATION-SECOND-DERIVATION-GAUSS-MANIN-AUDIT.md"


U, V, A, C, Z, W = sp.symbols("U V A C Z W")
G = V - U**2


def tangent_algebraic(expr: sp.Expr) -> sp.Expr:
    """Jacobian-syzygy lift fixing the multiplicative coordinates."""
    return sp.expand(sp.diff(G, V) * sp.diff(expr, U) - sp.diff(G, U) * sp.diff(expr, V))


def tangent_exponential(expr: sp.Expr) -> sp.Expr:
    """Exponential-compatible lift of the same logarithmic tangent field."""
    return sp.expand(
        sp.diff(G, V) * (sp.diff(expr, U) + A * sp.diff(expr, A))
        - sp.diff(G, U) * (sp.diff(expr, V) + C * sp.diff(expr, C))
    )


def auxiliary_D(expr: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(expr, Z) + W * sp.diff(expr, W))


def auxiliary_E(expr: sp.Expr) -> sp.Expr:
    return sp.expand(W * sp.diff(expr, W))


def check_two_lifts_and_chain_rule() -> None:
    assert tangent_algebraic(G) == 0
    assert tangent_exponential(G) == 0

    m, n = 2, 3
    z = m * U + n * V
    w = A**m * C**n
    lam = sp.expand(m * sp.diff(G, V) - n * sp.diff(G, U))
    polynomial = 5 + 2 * Z + 3 * W + Z**2 * W + 2 * Z * W**2
    pulled = polynomial.subs({Z: z, W: w})

    alg_expected = (lam * sp.diff(polynomial, Z)).subs({Z: z, W: w})
    exp_expected = (lam * auxiliary_D(polynomial)).subs({Z: z, W: w})
    vertical_expected = (lam * auxiliary_E(polynomial)).subs({Z: z, W: w})
    assert sp.expand(tangent_algebraic(pulled) - alg_expected) == 0
    assert sp.expand(tangent_exponential(pulled) - exp_expected) == 0
    assert sp.expand(
        tangent_exponential(pulled) - tangent_algebraic(pulled) - vertical_expected
    ) == 0

    # The algebraic lift descends through (G,A-2,C-3); the exponential lift
    # does not preserve the two constant multiplicative relations.
    assert tangent_algebraic(A - 2) == 0
    assert tangent_algebraic(C - 3) == 0
    assert tangent_exponential(A - 2) == A
    assert tangent_exponential(C - 3) == 2 * U * C


def apply_to_formal_jet(coefficients: dict[int, sp.Expr]) -> dict[int, sp.Expr]:
    """T(sum c_s q_s), where T(q_s)=lambda q_(s+1)."""
    lam = 2 + 6 * U  # node (m,n)=(2,3) for G=V-U^2
    result: dict[int, sp.Expr] = {}
    for index, coefficient in coefficients.items():
        result[index] = result.get(index, 0) + tangent_algebraic(coefficient)
        result[index + 1] = result.get(index + 1, 0) + coefficient * lam
    return {index: sp.expand(value) for index, value in result.items() if value != 0}


def check_iterates_are_triangular_D_jets() -> None:
    lam = 2 + 6 * U
    coefficients = {0: sp.Integer(1)}
    for order in range(1, 8):
        coefficients = apply_to_formal_jet(coefficients)
        assert set(coefficients).issubset(set(range(order + 1)))
        assert sp.expand(coefficients[order] - lam**order) == 0
        # No independent E-labelled symbol is ever produced.
        assert all(isinstance(index, int) for index in coefficients)


def check_exact_euler_kernel() -> None:
    K = 7
    polynomial = W - sum(Z**r / factorial(r) for r in range(K))
    iterate = polynomial
    for _ in range(K):
        assert sp.simplify(iterate.subs({Z: 0, W: 1})) == 0
        iterate = auxiliary_D(iterate)
    assert auxiliary_E(polynomial).subs({Z: 0, W: 1}) == 1
    # The algebraic tangent lift sees partial_Z instead and is not Roy-small.
    assert sp.diff(polynomial, Z).subs({Z: 0, W: 1}) == -1
    cleared = sp.expand(factorial(K - 1) * polynomial)
    assert all(coefficient.q == 1 for coefficient in sp.Poly(cleared, Z, W).coeffs())


def check_generic_tangent_rank_one() -> None:
    gu, gv, a, b = sp.symbols("g_u g_v a b", nonzero=True)
    # Over the curve function field, a*g_u+b*g_v=0 forces
    # (a,b)=(b/g_u)*(g_v,-g_u), displayed by the zero determinant.
    solved_a = -b * gv / gu
    determinant = sp.det(sp.Matrix([[solved_a, b], [gv, -gu]]))
    assert sp.simplify(determinant) == 0


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    u = Fraction(27, 20)
    full_inverse = t0 + t1
    assert t1 < t0 < s0 < u
    assert full_inverse == Fraction(9, 5)
    assert full_inverse > u


def check_document_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = [
        "JACOBIAN_SYZYGY_TANGENT_DERIVATION:                 Q_DEFINED_AND_PREDECLARED",
        "TANGENT_DERIVATION_RANK_AT_SMOOTH_GENERIC_POINT:    ONE",
        "EXPONENTIAL_COMPATIBLE_LIFT_ON_ROY_P:               LAMBDA_TIMES_D",
        "NUMERICAL_RELATION_QUOTIENT_LIFT_ON_ROY_P:          LAMBDA_TIMES_PARTIAL_Z",
        "DIFFERENCE_OF_THE_TWO_LIFTS:                        LAMBDA_TIMES_E",
        "BOTH_LIFTS_SIMULTANEOUSLY_ROY_SMALL:                FALSE",
        "GAUSS_MANIN_OR_D_MODULE_GROWING_EULER_PACKET:       NOT_SUPPLIED",
        "CERTIFICATE_OBSERVATION_KERNEL_SHRINKS:             FALSE",
        "SECOND_RATIONAL_ROY_SMALL_DERIVATION:               NOT_CONSTRUCTED",
        "SCHANUEL_PROVED:                                    FALSE",
    ]
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_two_lifts_and_chain_rule()
    check_iterates_are_triangular_D_jets()
    check_exact_euler_kernel()
    check_generic_tangent_rank_one()
    check_exponents()
    check_document_anchors()
    print("T4_FIXED_RELATION_SECOND_DERIVATION_GAUSS_MANIN: PASS")
    print("TANGENT_SYMBOL_RANK: ONE")
    print("ROY_SMALL_LIFT: LAMBDA*D ONLY")
    print("EULER_DIFFERENCE_REQUIRES_UNCONTROLLED_SECOND_LIFT: TRUE")
    print("SECOND_RATIONAL_ROY_SMALL_DERIVATION: NOT_CONSTRUCTED")


if __name__ == "__main__":
    main()
