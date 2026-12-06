#!/usr/bin/env python3
"""Exact audits for Note 1700's terminal scalar-weight closure."""

from fractions import Fraction

import sympy as sp


def check_projective_scaling():
    z, a = sp.symbols("z a", positive=True)
    roots = sp.symbols("s0:4", positive=True)
    u = z / (1 - z)
    scaled_roots = [s / a for s in roots]
    projective = sp.prod((u - v) / (1 + v) for v in scaled_roots)
    r = [s / (a + s) for s in roots]
    target = sp.prod(z - ri for ri in r) / (1 - z) ** len(roots)
    assert sp.factor(projective - target) == 0

    # Scaling preserves monicity after the visible a^gamma is removed.
    beta = [0, 2, 5]
    gamma = 7
    coefficients = [sp.Rational(2, 3), -4, sp.Rational(5, 2)]
    y = sp.symbols("y", positive=True)
    residual = y**gamma + sum(c * y**b for c, b in zip(coefficients, beta))
    scaled = sp.expand(residual.subs(y, a * u) / a**gamma)
    expected = u**gamma + sum(
        c * a ** (b - gamma) * u**b
        for c, b in zip(coefficients, beta)
    )
    assert sp.factor(scaled - expected) == 0


def check_weight_bound():
    # Exact rational samples, including nodes on both sides of 1.
    z_values = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5)]
    nodes = [Fraction(1, 4), Fraction(1, 2), Fraction(2, 1), Fraction(4, 1)]
    q = [7, 8, 9, 10]
    a = nodes[2]
    N = 19
    c_j = Fraction(2, 5)  # 1-z_1 for J=[1/5,3/5]
    upper_nodes = [max(Fraction(1), x, a) for x in nodes]
    lower_bound = c_j ** (N - 1)
    for upper, exponent in zip(upper_nodes, q):
        lower_bound *= upper ** (-exponent)

    for z in z_values:
        weight = (1 - z) ** (N - 1)
        for x, exponent in zip(nodes, q):
            weight *= (x * (1 - z) + a * z) ** (-exponent)
        assert weight >= lower_bound


def check_ledger():
    # If |n_m| <= H_S then log^+ max(b^n_m,a) <= H_S |log b|.
    for b in (sp.Rational(2), sp.Rational(1, 2), sp.Rational(3, 2)):
        exponents = [-3, -1, 0, 2, 4]
        h_s = max(abs(n) for n in exponents)
        nodes = [b**n for n in exponents]
        for a in nodes:
            for x in nodes:
                lhs = max(0.0, float(sp.log(max(x, a))))
                rhs = float(h_s * abs(sp.log(b)))
                assert lhs <= rhs + 1e-12

    # The possibly genuine S^2*T term is lower order only after S is fixed.
    for s in (2, 5, 11):
        ratios = [(s * s * t) / (s * t * sp.log(t))
                  for t in (10**4, 10**8, 10**16)]
        assert all(ratios[i + 1] < ratios[i]
                   for i in range(len(ratios) - 1))


def main():
    check_projective_scaling()
    check_weight_bound()
    check_ledger()
    print("terminal scalar-weight audit: PASS")


if __name__ == "__main__":
    main()
