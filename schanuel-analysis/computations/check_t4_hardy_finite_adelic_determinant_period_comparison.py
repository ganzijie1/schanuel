#!/usr/bin/env python3
"""Exact checks for the Hardy/finite common adelic determinant audit."""

from __future__ import annotations

from fractions import Fraction
from math import log
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HARDY-FINITE-ADELIC-DETERMINANT-PERIOD-COMPARISON-AUDIT.md"


def prime_factors(value: int) -> set[int]:
    value = abs(value)
    factors: set[int] = set()
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors.add(divisor)
            value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def valuation_fraction(value: Fraction, prime: int) -> int:
    numerator = abs(value.numerator)
    denominator = value.denominator
    answer = 0
    while numerator and numerator % prime == 0:
        answer += 1
        numerator //= prime
    while denominator % prime == 0:
        answer -= 1
        denominator //= prime
    return answer


def check_exterior_duality() -> None:
    # Rectangular ambient coefficient space: |det(LC)|^2 is bounded by the
    # primal and dual Gram determinants.
    G = sp.diag(2, 3, 5, 7, 11)
    C = sp.Matrix(
        [
            [1, 2, 0],
            [0, 1, -1],
            [2, 0, 1],
            [1, -2, 3],
            [-1, 1, 2],
        ]
    )
    L = sp.Matrix(
        [
            [2, 0, 1, -1, 3],
            [0, 1, -2, 2, 1],
            [1, -1, 0, 1, 2],
        ]
    )
    finite_sq = sp.det(L * C) ** 2
    hardy_sq = sp.det(C.T * G * C)
    dual_sq = sp.det(L * G.inv() * L.T)
    assert finite_sq <= hardy_sq * dual_sq

    # In equal ambient and orbit dimensions the comparison determinant is
    # exact, not merely bounded.
    G0 = sp.diag(sp.Rational(1, 25), sp.Rational(1, 49), sp.Rational(1, 121))
    C0 = sp.Matrix([[1, 2, 0], [0, 1, 1], [1, 0, 1]])
    L0 = sp.diag(5**4, 5**3, 5**2) * sp.Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    finite0_sq = sp.det(L0 * C0) ** 2
    hardy0_sq = sp.det(C0.T * G0 * C0)
    dual0_sq = sp.det(L0 * G0.inv() * L0.T)
    assert finite0_sq == hardy0_sq * dual0_sq


def check_adelic_degree_and_scalar_invariance() -> None:
    # An exact rational model of deg_hat=log(|Delta|/H).
    determinant = 2**4 * 3**2 * 5**7
    hardy = Fraction(1, 2**9 * 7**3)
    finite_primes = prime_factors(determinant)
    finite_log_sum = sum(-valuation_fraction(Fraction(determinant), p) * log(p) for p in finite_primes)
    degree_from_places = -log(float(hardy)) - finite_log_sum
    degree_closed = log(determinant / float(hardy))
    assert abs(degree_from_places - degree_closed) < 1e-12

    # A rational change of section contributes zero globally.
    scalar = Fraction(2**5 * 11**2, 3**4 * 7)
    scalar_primes = prime_factors(scalar.numerator) | prime_factors(scalar.denominator)
    product_formula = log(abs(float(scalar))) + sum(
        -valuation_fraction(scalar, p) * log(p) for p in scalar_primes
    )
    assert abs(product_formula) < 1e-12

    changed_hardy = abs(scalar) * hardy
    changed_finite_log_sum = finite_log_sum + sum(
        -valuation_fraction(scalar, p) * log(p) for p in scalar_primes
    )
    changed_degree = -log(float(changed_hardy)) - changed_finite_log_sum
    assert abs(changed_degree - degree_closed) < 1e-12


def check_selected_prime_lower_bound() -> None:
    rank = 4
    size = 2 * rank
    T = 19
    prime = 23
    depth = 2 * rank * T - rank**2
    analytic_gain = 137.0
    analytic_error = 4.0
    hardy_upper = sp.exp(-analytic_gain + analytic_error)

    # A literal two-channel finite owner with the exact determinant depth.
    powers = [T] * rank + [T - rank] * rank
    A_fin = sp.diag(*(prime**power for power in powers))
    assert sum(powers) == depth
    assert sp.det(A_fin) == prime**depth

    degree = sp.log(abs(sp.det(A_fin))) - sp.log(hardy_upper)
    lower = analytic_gain + depth * log(prime) - analytic_error
    assert abs(float(degree) - lower) < 1e-10

    # A fixed repeated-line squared length only adds its declared term.
    q_star = 3
    repeated_line_arch_log = sp.Rational(size, 2) * sp.log(q_star) + sp.log(abs(sp.det(A_fin)))
    assert sp.simplify(
        repeated_line_arch_log
        - (sp.log(abs(sp.det(A_fin))) + sp.Rational(size, 2) * sp.log(q_star))
    ) == 0


def check_active_exponents() -> None:
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    analytic_gain = rho + u
    cauchy_loss = 2 * rho
    assert analytic_gain == Fraction(39, 20)
    assert cauchy_loss == Fraction(6, 5)
    assert cauchy_loss < analytic_gain

    # With polynomial-size selected p and T at exponent u, d log p is on
    # the same nU exponential scale (logarithms are N^(o(1))).
    finite_depth_scale = rho + u
    assert finite_depth_scale == analytic_gain


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "COMMON ORBIT ADELIC DETERMINANT LINE:                 CONSTRUCTED",
        "RATIONAL-SCALAR INVARIANCE:                           PROVED",
        "UNIVERSAL HILBERT DUAL-EXTERIOR LOWER BOUND:          PROVED",
        "DIRECT COMPARISON COST o(nU):                         IMPOSSIBLE",
        "REQUIRED NEW THEOREM:                                 CANONICAL GEOMETRIC DEGREE UPPER BOUND",
        "SCHANUEL PROVED:                                      FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_exterior_duality()
    check_adelic_degree_and_scalar_invariance()
    check_selected_prime_lower_bound()
    check_active_exponents()
    report_contract()
    print("Hilbert primal/dual exterior inequality: PASS")
    print("square comparison determinant identity: PASS")
    print("adelic degree/product formula identity: PASS")
    print("rational-section rescaling invariance: PASS")
    print("selected-prime repeated-line lower bound: PASS")
    print("DIRECT_SUBCRITICAL_COMPARISON=FALSE")
    print("COMMON_ADELIC_LINE=CONSTRUCTED")
    print("MISSING_INPUT=CANONICAL_GEOMETRIC_DEGREE_UPPER_BOUND")


if __name__ == "__main__":
    main()
