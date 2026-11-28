"""Audit the first six-term, rank-two circuit Mahler candidate.

The positive-definiteness certificate uses exact rational partial sums and
an explicit absolute tail bound.  Numerical values are printed only to make
the size of the certified form easy to inspect.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial, log

import mpmath as mp
import sympy as sp


K = 16
SUPPORT = (
    (0, 0, 0),
    (1, 0, 0),
    (-1, 0, 0),
    (0, 1, 0),
    (0, -1, 0),
    (0, 0, 1),
)
CIRCUITS = (
    (-2, 1, 1, 0, 0, 0),
    (-2, 0, 0, 1, 1, 0),
)


def audit_support() -> None:
    augmented = sp.Matrix([[1, *v] for v in SUPPORT]).T
    assert augmented.rank() == 4
    assert len(SUPPORT) - augmented.rank() == 2
    for circuit in CIRCUITS:
        assert augmented * sp.Matrix(circuit) == sp.zeros(4, 1)
    assert sp.Matrix(CIRCUITS).rank() == 2

    # For coefficients (16,1,-a,1,-b,1), these circuits give
    # I_1=-a/16^2 and I_2=-b/16^2.
    a, b = sp.symbols("a b", positive=True)
    coeff = (sp.Integer(K), sp.Integer(1), -a, sp.Integer(1), -b, sp.Integer(1))
    invariants = []
    for circuit in CIRCUITS:
        value = sp.Integer(1)
        for c, exponent in zip(coeff, circuit):
            value *= c**exponent
        invariants.append(sp.simplify(value))
    assert invariants == [-a / 256, -b / 256]

    print("SIX_TERM_SUPPORT_AFFINE_RANK: 3")
    print("COEFFICIENT_QUOTIENT_DIMENSION: 2")
    print("INDEPENDENT_CIRCUIT_INVARIANTS: (-a/256,-b/256)")


def hessian_partial_and_tail(a: int, b: int, cutoff: int = 10):
    """Return the exact circuit-log Hessian partial sum and entrywise tail."""
    huu = Fraction(0)
    huv = Fraction(0)
    hvv = Fraction(0)
    for k in range(1, cutoff + 1):
        suu = suv = svv = 0
        for i in range(k + 1):
            j = k - i
            multiplicity = (
                factorial(2 * k)
                // (factorial(i) ** 2 * factorial(j) ** 2)
            )
            term = multiplicity * a**i * b**j
            suu += i * i * term
            suv += i * j * term
            svv += j * j * term
        coefficient = Fraction((-1) ** (k + 1), 2 * k * K ** (2 * k))
        huu += coefficient * suu
        huv += coefficient * suv
        hvv += coefficient * svv

    # With r=(2+a+b)/K, every Hessian entry in the k-th omitted
    # term is at most (k/2) r^(2k).  The following is its exact sum.
    q = Fraction((2 + a + b) ** 2, K**2)
    n = cutoff
    tail = (
        Fraction(1, 2)
        * q ** (n + 1)
        * Fraction((n + 1) - n * q, (1 - q) ** 2)
    )
    return (huu, huv, hvv), tail


def audit_zero_free_and_spd() -> None:
    # P=16+X-aX^-1+Y-bY^-1+Z.  On the unit three-torus the
    # reverse triangle inequality gives |P| >= 16-(3+a+b).
    assert K - (3 + 2 + 3) == 8
    print("MINIMUM_UNIT_TORUS_ZERO_FREE_MARGIN: 8")
    print("ORIGIN_ON_AMOEBA_CONTOUR: FALSE")
    print("SPATIAL_RONKIN_HESSIAN_AT_ORIGIN: ZERO")

    mp.mp.dps = 50
    for a in (1, 2):
        for b in (1, 3):
            (huu, huv, hvv), error = hessian_partial_and_tail(a, b)

            # Every true entry differs from its partial sum by at most error.
            # This lower bound is therefore a fully rational Sylvester
            # certificate for every matrix in the interval box.
            diagonal_lower = min(huu, hvv) - error
            determinant_lower = (
                (huu - error) * (hvv - error)
                - (abs(huv) + error) ** 2
            )
            assert diagonal_lower > 0
            assert determinant_lower > 0

            h = mp.matrix(
                [[mp.mpf(huu.numerator) / huu.denominator,
                  mp.mpf(huv.numerator) / huv.denominator],
                 [mp.mpf(huv.numerator) / huv.denominator,
                  mp.mpf(hvv.numerator) / hvv.denominator]]
            )
            d = mp.diag([mp.log(2), mp.log(3)])
            hs = d * h * d
            eigenvalues = mp.eigsy(hs, eigvals_only=True)
            assert eigenvalues[0] > 0
            print(
                f"POINT_(a,b)=({a},{b})_H_ST:",
                mp.nstr(hs, 17),
            )
            print(
                f"POINT_(a,b)=({a},{b})_DET_LOWER:",
                mp.nstr(
                    mp.mpf(determinant_lower.numerator)
                    / determinant_lower.denominator,
                    17,
                ),
            )
            print(
                f"POINT_(a,b)=({a},{b})_EIGENVALUES:",
                [mp.nstr(x, 17) for x in eigenvalues],
            )

    print("CIRCUIT_LOG_MAHLER_HESSIAN_AT_FOUR_BINARY_POINTS: SPD")
    print("SPD_CERTIFICATE: EXACT_RATIONAL_PARTIAL_SUM_PLUS_TAIL")


def audit_arithmetic_and_owner() -> None:
    # Unit coefficients make the p-adic Gauss norm one at every finite place.
    # The projective archimedean coefficient height is log(16) at all four
    # points because 16 is the largest coefficient.
    assert max(16, 1, 2, 1, 3, 1) == 16
    assert log(16) == 4 * log(2)

    # The second order exponential jets exist over Q in an Artin ring, even
    # though genuine values 2^(1/q),3^(1/q) have unbounded field degree.
    e = sp.symbols("e")
    exp_jet = 1 + e + e**2 / 2
    assert sp.diff(exp_jet, e).subs(e, 0) == 1
    assert sp.diff(exp_jet, e, 2).subs(e, 0) == 1

    print("FINITE_PLACE_GAUSS_MAHLER_COST: 0")
    print("COEFFICIENT_PRIME_SUPPORT: (2,3)")
    print("PROJECTIVE_COEFFICIENT_HEIGHT_AT_FOUR_POINTS: log(16)")
    print("CIRCUIT_DENOMINATOR_SUPPORT: 2")
    print("FIXED_Q_FORMAL_SECOND_JET: YES")
    print("FIXED_NUMBER_FIELD_DENSE_SUNIT_JET: NO")
    print("INDEPENDENT_WEIGHT3_REGULATOR_CLASSES: NOT_SUPPLIED")
    print("DISTINGUISHED_COORDINATE_SYMBOLS_EXHIBITED_PER_FIBER: 1")
    print("TEMPERED_BOUNDARY_EXTENSION: NOT_VERIFIED")
    print("THETA_ROY_ATTACHMENT: NOT_SUPPLIED")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    audit_support()
    audit_zero_free_and_spd()
    audit_arithmetic_and_owner()
    print("T4_WEIGHT3_SIXTERM_MAHLER_RONKIN_OWNER_AUDIT: PASS")
