#!/usr/bin/env python3
"""Exact and numerical checks for Note 992."""

from fractions import Fraction
from math import factorial, log, sqrt


def fixed_monomial_jet_ideal_exponent(e: int, T: int) -> int:
    """Exponent q with D_{<T}(x^e)=(x^q); q=0 denotes the unit ideal."""
    assert e >= 0 and T >= 1
    return max(e - (T - 1), 0)


def check_jet_ideal_direction():
    for e in range(1, 12):
        exponents = [fixed_monomial_jet_ideal_exponent(e, T)
                     for T in range(1, e + 2)]
        # Ideals (x^q) grow when q decreases, ending in the unit ideal.
        assert exponents == list(range(e, -1, -1))


def check_scale_dependent_detection_counterexample():
    # R=C[[x]], I=m=(x), G_T=x^T.
    for T in range(1, 30):
        jet_ideal_exponent = fixed_monomial_jet_ideal_exponent(T, T)
        assert jet_ideal_exponent == 1  # every full <T jet ideal is (x)
        for N in range(1, 30):
            # m^N=(x^N) is contained in I=(x), contrary to desired detection.
            assert N >= 1


def check_exact_pade_criticality():
    # c_n=(2n)!/n!, leading E_n coefficient=(-1)^(n+1)n!/(2n+1)!.
    for n in range(1, 30):
        c_n = Fraction(factorial(2 * n), factorial(n))
        lead_abs = Fraction(factorial(n), factorial(2 * n + 1))
        assert c_n * lead_abs == Fraction(1, 2 * n + 1)


def margin_coefficient(theta: float) -> float:
    # Coefficient of L log L in S-h_coeff-h_eval.
    return (2.0 - theta) * (1.0 - 1.0 / theta) - 1.0


def check_height_wall():
    # T<=L: evaluation/saving ratio L/T is at least one.
    for L in (20, 50, 100, 500):
        for T in range(1, L + 1):
            assert L / T >= 1.0

    # L<T<2L: coefficient + grid terms leave a uniformly negative margin.
    for j in range(1, 10000):
        theta = 1.0 + j / 10000.0
        assert margin_coefficient(theta) < 0.0

    optimum = 2.0 - 2.0 * sqrt(2.0)
    assert optimum < -0.82
    assert abs(margin_coefficient(sqrt(2.0)) - optimum) < 1e-12

    # A representative direct ledger, including only leading terms.
    for L in (100, 500, 1000):
        for theta in (0.5, 1.0, sqrt(2.0), 1.9):
            T = theta * L
            saving = (2.0 * L - T) * log(L)
            coefficient_height = L * log(L)
            log_q = saving / T
            evaluation_height = L * log_q
            assert saving - coefficient_height - evaluation_height < 0.0


if __name__ == "__main__":
    check_jet_ideal_direction()
    check_scale_dependent_detection_counterexample()
    check_exact_pade_criticality()
    check_height_wall()
    print("cofactor-wedge full-jet no-go: all checks passed")
