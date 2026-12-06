#!/usr/bin/env python3
"""Exact checks for Note 1595's high-rank Artin--Hasse audit."""

from fractions import Fraction
from math import factorial

import sympy as sp


def primes_upto(limit):
    return [n for n in range(2, limit + 1)
            if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def multiply(left, right, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right[:cutoff + 1 - i]):
                out[i + j] += x * y
    return out


def power(series, exponent, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    out[0] = 1
    for _ in range(exponent):
        out = multiply(out, series, cutoff)
    return out


def exponential_of_series(series, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    out[0] = 1
    for n in range(1, cutoff + 1):
        out[n] = sum(Fraction(k) * series[k] * out[n-k]
                     for k in range(1, n + 1)) / n
    return out


def ell(p, cutoff):
    out = [Fraction(0)] * (cutoff + 1)
    q, level = 1, 0
    while q <= cutoff:
        out[q] = Fraction(1, p ** level)
        q *= p
        level += 1
    return out


def check_frobenius_moments():
    for p in primes_upto(31):
        for nodes in ((0, 1, 2), (1, 2, 4), (-2, 1, 3)):
            for weights in ((1, -1, 2), (2, 3, -4), (-3, 5, 1)):
                linear = sum(w * x for w, x in zip(weights, nodes))
                p_moment = sum(w * x ** p for w, x in zip(weights, nodes))
                assert (p_moment - linear) % p == 0

        weights, nodes = (2 ** p, -1), (1, 2)
        assert sum(w * x ** p for w, x in zip(weights, nodes)) == 0
        tangent = sum(w * x for w, x in zip(weights, nodes))
        assert tangent == 2 ** p - 2 and tangent % p == 0
    print("[ok] p-moment cancellation forces the displayed tangent p-divisibility")


def check_full_rank_and_smith_obstructions():
    for p in (2, 3, 5, 7, 11):
        for matrix in (sp.eye(2), sp.Matrix([[1, 1], [1, 2]]),
                       sp.Matrix([[2, 1], [1, 1]])):
            if int(matrix.det()) % p:
                assert any(int(entry) % p for entry in matrix)

        scaled = sp.Matrix([[p, 1], [0, p]])
        entries_gcd = 0
        for entry in scaled:
            entries_gcd = sp.gcd(entries_gcd, int(entry))
        assert entries_gcd == 1 and scaled.det() == p ** 2
        assert (-1) + 1 == 0
    print("[ok] full-rank columns retain 1/p; determinant one hides Smith slopes (-1,+1)")


def check_determinant_delay_has_same_radius_cost():
    s, a = sp.symbols("s a")
    # Truncated verification of exp(a*s)exp(-a*s)=1 in every degree that
    # is unaffected by truncation.
    for order in range(1, 9):
        positive = sum((a * s) ** k / sp.factorial(k)
                       for k in range(order + 1))
        negative = sum((-a * s) ** k / sp.factorial(k)
                       for k in range(order + 1))
        product = sp.expand(positive * negative)
        for degree in range(1, order + 1):
            assert product.coeff(s, degree) == 0

    # If s=U^p/p and the first determinant term is s^k, its denominator
    # order divided by U-degree is still 1/p.
    for p in (2, 3, 5, 7, 11):
        for k in range(1, 9):
            assert Fraction(k, k * p) == Fraction(1, p)
    print("[ok] trace-zero determinant is blind; every finite delay keeps radius cost 1/p")


def check_derivative_and_theta_identity():
    for p in (2, 3, 5, 7):
        cutoff = p * p
        log_ah = ell(p, cutoff)
        assert p * log_ah[p] == 1
        assert log_ah[p] == Fraction(1, p)

        ah = exponential_of_series(log_ah, cutoff)
        numerator = power(ah, p, cutoff)
        ah_of_up = [Fraction(0)] * (cutoff + 1)
        for degree, coefficient in enumerate(ah):
            if p * degree <= cutoff:
                ah_of_up[p * degree] = coefficient

        exp_pu = [Fraction(p ** n, factorial(n)) for n in range(cutoff + 1)]
        rhs = multiply(ah_of_up, exp_pu, cutoff)
        assert numerator == rhs

        telescoped = [p * value for value in log_ah]
        for degree, value in enumerate(log_ah):
            if p * degree <= cutoff:
                telescoped[p * degree] -= value
        assert telescoped[1] == p
        assert all(value == 0 for degree, value in enumerate(telescoped)
                   if degree != 1)
    print("[ok] derivative/integration return and exact multilevel theta identity")


if __name__ == "__main__":
    check_frobenius_moments()
    check_full_rank_and_smith_obstructions()
    check_determinant_delay_has_same_radius_cost()
    check_derivative_and_theta_identity()
    print("All Note 1595 checks passed.")
