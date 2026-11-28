#!/usr/bin/env python3
"""Check the production/Roy/normal-parameter intertwiner no-go."""

from pathlib import Path

import sympy as sp

from check_t4_sixterm_roy_analytic_hasse_local_etale_chart import (
    substitution_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-PRODUCTION-ETALE-NORMAL-INTERTWINER-NOGO-AUDIT.md"
Z, W, t = sp.symbols("Z W t")


def hasse_w_vector(poly: sp.Expr, z0: int, w0: int, height: int) -> sp.Matrix:
    return sp.Matrix(
        [
            sp.diff(poly, W, k).subs({Z: z0, W: w0}) / sp.factorial(k)
            for k in range(height)
        ]
    )


def orbit_vector(poly: sp.Expr, z0: int, w0: int, height: int) -> sp.Matrix:
    flowed = sp.expand(poly.subs({Z: z0 + t, W: w0 * sp.exp(t)}))
    return sp.Matrix(
        [sp.diff(flowed, t, k).subs(t, 0) for k in range(height)]
    )


def check_kernel_counterexamples() -> None:
    z0, w0 = 2, 3
    for height in range(2, 8):
        p_z = Z - z0
        assert hasse_w_vector(p_z, z0, w0, height) == sp.zeros(height, 1)
        orbit_z = orbit_vector(p_z, z0, w0, height)
        assert orbit_z[0] == 0 and orbit_z[1] == 1

        # If production were interpreted as Z instead, W-w0 is the witness.
        p_w = W - w0
        z_hasse = sp.Matrix(
            [
                sp.diff(p_w, Z, k).subs({Z: z0, W: w0}) / sp.factorial(k)
                for k in range(height)
            ]
        )
        assert z_hasse == sp.zeros(height, 1)
        orbit_w = orbit_vector(p_w, z0, w0, height)
        assert orbit_w[0] == 0 and orbit_w[1] == w0


def stirling_matrix(height: int, node: int = 3) -> sp.Matrix:
    return sp.Matrix(
        height,
        height,
        lambda k, j: (
            sp.functions.combinatorial.numbers.stirling(k, j, kind=2)
            * node**j
            * sp.factorial(j)
            if j <= k
            else 0
        ),
    )


def check_restricted_stirling_comparison() -> None:
    node = 3
    for height in range(1, 9):
        matrix = stirling_matrix(height, node)
        exponent = height * (height - 1) // 2
        expected = node**exponent * sp.prod(
            sp.factorial(k) for k in range(height)
        )
        assert matrix.det() == expected

        divided = sp.diag(
            *[sp.Rational(1, sp.factorial(k)) for k in range(height)]
        ) * matrix
        assert divided.det() == node**exponent

        # Verify on arbitrary degree-<H polynomials in W.
        coefficients = sp.Matrix(sp.symbols(f"c0:{height}"))
        poly = sum(coefficients[j] * W**j for j in range(height))
        hasse = hasse_w_vector(poly, 0, node, height)
        orbit = orbit_vector(poly, 0, node, height)
        assert sp.simplify(matrix * hasse - orbit) == sp.zeros(height, 1)

        # Compose with x(t)=lambda*t+2*t^2.  Determinant is (3/lambda)^S.
        lam = 5
        normal_substitution = substitution_matrix(lam * t + 2 * t**2, height)
        combined = normal_substitution.inv() * divided
        assert sp.factor(combined.det()) == sp.Rational(node, lam) ** exponent


def check_wronskian_factorization_is_not_based() -> None:
    q_symbols = sp.symbols("q0:8")
    q_series = sum(q_symbols[k] * t**k for k in range(8))
    z0 = 2
    for height in range(1, 7):
        matrix = sp.Matrix(
            height,
            height,
            lambda row, column: sp.diff(
                (z0 + t) ** column * q_series, t, row
            ).subs(t, 0),
        )
        factorial_product = sp.prod(sp.factorial(j) for j in range(height))
        assert sp.factor(matrix.det()) == factorial_product * q_symbols[0] ** height
        divided = sp.diag(
            *[sp.Rational(1, sp.factorial(k)) for k in range(height)]
        ) * matrix
        assert sp.factor(divided.det()) == q_symbols[0] ** height


def check_budget() -> None:
    rho = sp.Rational(3, 5)
    u = sp.Rational(27, 20)
    assert 2 * rho == sp.Rational(6, 5)
    assert 2 * rho < u
    assert u - 2 * rho == sp.Rational(3, 20)


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "UNIVERSAL_PRODUCTION_T_EQUALS_ROY_T:                FALSE",
        "UNIVERSAL_PRODUCTION_T_EQUALS_RELATION_X:           FALSE",
        "MINIMAL_DEPTH2_KERNEL_COUNTEREXAMPLE:               P=Z-Z_0",
        "ETA_TSYM_TO_PRODUCTION_HASSE:                       PROVED_UNIMODULAR",
        "ROY_T_TO_RELATION_X_HASSE:                          PROVED_CONDITIONAL",
        "PRODUCTION_HASSE_TO_ROY_ORBIT_ON_FULL_RAW_LATTICE: IMPOSSIBLE",
        "PRODUCTION_HASSE_TO_ROY_ORBIT_ON_P_OF_W:            PROVED_STIRLING",
        "P_OF_W_RESTRICTION_CONTAINS_WRONSKIAN_COLUMNS:      FALSE",
        "WRONSKIAN_ANALYTIC_T_FACTORIZATION_IS_BASED:        FALSE_Q0_POWER",
        "SAME_RAW_COLUMNS_BASED_ORBIT_FACTORIZATION:         OPEN_EXTRA_CONDITION",
        "FIXED_8_3_NUMERICAL_THREE_IDENTIFIES_PARAMETERS:    FALSE",
        "COMPARISON_DENOMINATOR_EXPONENT_IF_FACTORABLE:      2rho=6/5",
        "SCHANUEL_PROVED:                                    FALSE",
        "3^(H(H-1)/2) product_(k=0)^(H-1) k!",
        "ArithmeticOrbitFactorization",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_kernel_counterexamples()
    check_restricted_stirling_comparison()
    check_wronskian_factorization_is_not_based()
    check_budget()
    check_audit_anchors()
    print("production T / Roy t universal identity: impossible")
    print("minimal kernel witness: P=Z-Z0")
    print("restricted P(W) comparison: Stirling matrix, exact determinant")
    print("same Wronskian columns: restriction fails")
    print("minimum repair: based ArithmeticOrbitFactorization")
    print("T4_SIXTERM_PRODUCTION_ETALE_NORMAL_INTERTWINER_NOGO: PASS")


if __name__ == "__main__":
    main()
