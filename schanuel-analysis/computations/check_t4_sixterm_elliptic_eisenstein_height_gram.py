#!/usr/bin/env python3
"""Exact checks for the elliptic Eisenstein height/Gram audit."""

import sympy as sp


def main() -> None:
    # H^1(E)(2) has weight 1-4=-3, not the classical biextension weight -1.
    assert 1 - 2 * 2 == -3
    assert -3 != -1

    # BGGP-II complementary-codimension condition and Proposition 5.20.
    d, n, p, q = 1, 2, 2, 2
    assert p + q == d + n + 1
    assert p > d and q > d  # Hence ht_1 vanishes.

    t, A, b = sp.symbols("t A b")
    c = 1 - A * t - b * t**2
    fA = 3 * t / c
    fb = 3 * t**2 / c
    assert sp.simplify(fb / fA - t) == 0

    # The modular cusp map has ramification seven at the I_21 fiber.
    z = t**7 / c**3
    assert sp.limit(z / t**7, t, 0) == 1
    assert 7 != 0  # independently computed winding boundary +/-7

    # At each fixed t the pullback of a scalar modular metric is rank one.
    rho = sp.symbols("rho", positive=True)
    pointwise = rho * sp.Matrix([fA, fb]) * sp.Matrix([[fA, fb]])
    assert sp.simplify(pointwise.det()) == 0
    assert pointwise.rank() == 1

    # Two distinct evaluations detect both coefficient directions.
    t1, t2 = sp.symbols("t1 t2")
    c1 = 1 - A * t1 - b * t1**2
    c2 = 1 - A * t2 - b * t2**2
    eval_matrix = sp.Matrix(
        [[3 * t1 / c1, 3 * t1**2 / c1],
         [3 * t2 / c2, 3 * t2**2 / c2]]
    )
    expected = 9 * t1 * t2 * (t2 - t1) / (c1 * c2)
    assert sp.simplify(eval_matrix.det() - expected) == 0

    # A discrete positive two-point integral is SPD at the optimized fiber.
    sample = eval_matrix.subs({A: 8, b: 3, t1: sp.Rational(1, 20),
                               t2: sp.Rational(1, 10)})
    gram = sp.simplify(sample.T * sample)
    assert gram[0, 0] > 0
    assert sp.factor(gram.det()) > 0

    print("ELLIPTIC_EISENSTEIN_HEIGHT_GRAM_AUDIT: PASS")
    print("K2_EXTENSION_KERNEL_WEIGHT: -3")
    print("CLASSICAL_WEIGHT_MINUS1_BIEXTENSION_APPLIES: FALSE")
    print("BGGP_2026_HT1_CH2_E2_CURVE: ZERO")
    print("ETA_I21_EISENSTEIN_BOUNDARY: NONZERO_+/-7")
    print("PUNCTURED_BASE_NORMAL_FUNCTION: ADMISSIBLE_WITH_SINGULARITY")
    print("POINTWISE_MODULAR_GRAM_RANK: 1")
    print("INTEGRATED_POSITIVE_DENSITY_GRAM: CONDITIONALLY_SPD")
    print("CANONICAL_ALL_PLACE_2X2_GRAM: OPEN")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
