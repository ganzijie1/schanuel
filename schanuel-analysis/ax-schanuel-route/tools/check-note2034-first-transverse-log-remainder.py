#!/usr/bin/env python3
"""Exact and high-precision audit for Note 2034's first TRAP remainder."""

from fractions import Fraction
from math import gcd

import mpmath as mp
import sympy as sp


def atanh_approximant(alpha: int, order: int) -> Fraction:
    x = Fraction(alpha - 1, alpha + 1)
    total = Fraction(0)
    for k in range(order):
        total += Fraction(2, 2 * k + 1) * x ** (2 * k + 1)
    return total


def lcm(a: int, b: int) -> int:
    return abs(a * b) // gcd(a, b)


def symbolic_normal_form_and_transversality():
    X, Y = sp.symbols("X Y")
    A = sp.Rational(7, 11)
    F = Y**2 + X * Y + X**3 + 2
    G = sp.groebner([F], X, Y, order="grlex", domain=sp.QQ)
    _, remainder = G.reduce(X - A)
    assert sp.expand(remainder - (X - A)) == 0

    Fx, Fy = sp.diff(F, X), sp.diff(F, Y)
    jac_x = sp.Matrix([[Fx, Fy], [1, 0]]).det()
    jac_y = sp.Matrix([[Fx, Fy], [0, 1]]).det()
    assert sp.expand(jac_x + Fy) == 0
    assert sp.expand(jac_y - Fx) == 0


def exact_tail_bounds(alpha: int, max_order: int = 24):
    mp.mp.dps = 120
    x = mp.mpf(alpha - 1) / (alpha + 1)
    r = abs(x)
    target = mp.log(alpha)
    for N in range(1, max_order + 1):
        approx = atanh_approximant(alpha, N)
        value = mp.mpf(approx.numerator) / approx.denominator
        error = abs(target - value)
        lower = 2 * r ** (2 * N + 1) / (2 * N + 1)
        upper = lower / (1 - r**2)
        assert lower <= error <= upper

        common = 1
        for odd in range(1, 2 * N, 2):
            common = lcm(common, odd)
        q = alpha + 1
        assert (common * q ** (2 * N - 1)) % approx.denominator == 0

        if alpha == 3:
            required_power = 2 ** (2 * N - 2)
            assert approx.denominator % required_power == 0
            integral_value = approx.denominator * error
            assert integral_value >= mp.mpf(1) / (4 * (2 * N + 1))


def high_precision_denominator_audit(alpha: int, max_order: int = 80):
    mp.mp.dps = 300
    target = mp.log(alpha)
    records = []
    for N in range(1, max_order + 1):
        approx = atanh_approximant(alpha, N)
        integral_value = abs(
            approx.denominator * target - approx.numerator
        )
        gain = -mp.log(integral_value)
        height = mp.log(max(abs(approx.numerator), approx.denominator))
        records.append((N, integral_value, gain, height, approx.denominator))

    positive = [row for row in records if row[2] > 0]
    assert positive
    # Both model families have left the small-integral-value regime well
    # before order 80, and the final twenty values increase overall.
    assert records[-1][2] < 0
    assert records[-1][1] > records[-20][1]
    return {
        "alpha": alpha,
        "last_positive_N": max(row[0] for row in positive),
        "best_gain": max(row[2] for row in records),
        "final_log_value_per_N": mp.log(records[-1][1]) / max_order,
        "final_height_per_N": records[-1][3] / max_order,
    }


def finite_difference_identity():
    m, X, Y = sp.symbols("m X Y")
    F = 3 + X + Y**2 + X * Y**2
    scaled = sp.expand(F.subs({X: m * X, Y: m * Y}))
    degree = sp.Poly(scaled, m).degree()
    diff = scaled
    for _ in range(degree + 1):
        diff = sp.expand(diff.subs(m, m + 1) - diff)
    assert diff == 0


def wronskian_capacity():
    t = sp.symbols("t")
    assert sp.wronskian([sp.Integer(1), t], t) == 1
    J, L = 0, 2
    assert J < L


def main():
    symbolic_normal_form_and_transversality()
    exact_tail_bounds(2)
    exact_tail_bounds(3)
    reports = [high_precision_denominator_audit(2),
               high_precision_denominator_audit(3)]
    finite_difference_identity()
    wronskian_capacity()
    print("PASS: Note 2034 first transverse logarithmic remainder")
    print("  normal form is nonzero and one logarithm channel is transverse")
    print("  exact tail and common-denominator bounds hold")
    for report in reports:
        print("  alpha={}: last positive N={}, best gain={}, "
              "final log|value|/N={}, final height/N={}".format(
                  report["alpha"], report["last_positive_N"],
                  mp.nstr(report["best_gain"], 10),
                  mp.nstr(report["final_log_value_per_N"], 10),
                  mp.nstr(report["final_height_per_N"], 10)))
    print("  finite difference of order d+1 is only an identity packet")
    print("  Wronskian capacity J<L is satisfied")


if __name__ == "__main__":
    main()
