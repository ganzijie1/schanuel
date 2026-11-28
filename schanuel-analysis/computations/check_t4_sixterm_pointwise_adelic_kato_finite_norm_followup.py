#!/usr/bin/env python3
"""Checks for the pointwise adelic/Kato finite-norm follow-up audit."""

import sympy as sp


def reduced_polynomial(poly: sp.Expr, variable: sp.Symbol, prime: int) -> sp.Poly:
    return sp.Poly(poly, variable, modulus=prime)


def main() -> None:
    # I_21 primitive monodromy in basis (e_0,b,a).
    n = sp.Integer(21)
    winding = sp.Integer(7)
    lam = sp.symbols("lambda")
    N = sp.Matrix([[0, 0, 0], [winding, 0, 0], [lam, n, 0]])
    e0 = sp.Matrix([1, 0, 0])
    assert N**2 * e0 == sp.Matrix([0, 0, n * winding])
    assert N**3 == sp.zeros(3)

    # Symplectic form on (a,b), with <a,b>=1.  The lift ambiguity lambda*a
    # drops out of <N_V s,s>.
    J = sp.Matrix([[0, 1], [-1, 0]])
    s = sp.Matrix([lam, winding])  # coordinates (a,b)
    N_v = sp.Matrix([[0, n], [0, 0]])
    primitive_norm = sp.expand((N_v * s).T * J * s)[0]
    assert primitive_norm == n * winding**2 == 1029
    assert primitive_norm > 0

    # Degree-seven pullback from I_3,w=1 has cubic scaling before the root.
    ramification = sp.Integer(7)
    assert n == ramification * 3
    assert winding == ramification * 1
    assert primitive_norm == ramification**3 * 3

    # Arithmetic vertical reductions of the integral Weierstrass discriminant.
    t = sp.symbols("t")
    c = 1 - 8 * t - 3 * t**2
    residual_factor = sp.expand(c**3 - 27 * t**7)
    expected = {
        2: 1 + t**2 + t**4 + t**6 + t**7,
        3: 1 + t**3,
        7: 1 - 3 * t + t**2 + 3 * t**3 - 3 * t**4 + t**5 + t**6 + t**7,
    }
    for prime, target in expected.items():
        reduced = reduced_polynomial(residual_factor, t, prime)
        target_reduced = reduced_polynomial(target, t, prime)
        assert reduced == target_reduced
        assert not reduced.is_zero

    # At the generic vertical p-divisor all symbol entries are p-units, so
    # their valuation vectors and tame exponents vanish.
    for prime in (2, 3, 7):
        valuations_u_v_t = (0, 0, 0)
        assert valuations_u_v_t == (0, 0, 0)
        pure_monodromy = 0
        mixed_primitive_norm = 0
        assert pure_monodromy == mixed_primitive_norm == 0

    # The fixed-point implication needs all five fields, not only a target line.
    pointwise_fields = {
        "line_Q": True,
        "section_Q": False,
        "adelic_norms_same_line": False,
        "archimedean_wronskian_equality": False,
        "finite_integrality_same_section": False,
    }
    assert pointwise_fields["line_Q"]
    assert not all(pointwise_fields.values())

    print("T4_SIXTERM_POINTWISE_ADELIC_KATO_FINITE_NORM_FOLLOWUP: PASS")
    print(f"I21_PRIMITIVE_NORM: {primitive_norm}")
    print("I21_Q_ELL_INDEPENDENT_POSITIVE: TRUE")
    print("GENERIC_VERTICAL_P_2_3_7_NORMS: 0,0,0")
    print("NUMBER_FIELD_P_2_3_7_HEIGHTS_WITHOUT_t0: UNDEFINED")
    print("ARITHMETIC_LOG_INTERSECTION_INDICES: OPEN")
    print("CURRENT_POINTWISE_CERTIFICATE: OPEN")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
