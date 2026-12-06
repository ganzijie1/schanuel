#!/usr/bin/env python3
"""Audit the A^-1 slow-factor correction and its Hankel instability."""

from fractions import Fraction
import math
import sympy as sp


def exact_endpoint_state(N):
    n, A = 4 * N, 62 * N + 1
    term = math.prod(range(A, A + n))
    sums = [0, 0, 0]
    for r in range(n + 1):
        sums[0] += term
        sums[1] += r * term
        sums[2] += r * r * term
        if r < n:
            numerator = -term * (n - r) ** 2
            denominator = (r + 1) ** 2 * (A + r)
            term, remainder = divmod(numerator, denominator)
            assert remainder == 0
    return sums


def extend_moments(N, initial):
    n, A = 4 * N, 62 * N + 1
    t = sp.symbols("t")
    moments = list(initial)
    for k in range(5):
        polynomial = sp.Poly((t + 1) ** k * (t - n) ** 2, t)
        value = -(A - 1) * moments[k + 2]
        for (power,), coefficient in polynomial.terms():
            value -= int(coefficient) * moments[power]
        moments.append(value)
    return moments


def hankel_sign(N, initial):
    D = 114 * N
    moments = extend_moments(N, initial)
    q = [D * moments[j] + moments[j + 1] for j in range(7)]
    determinant = sp.Matrix([
        [q[i + j] for j in range(4)] for i in range(4)
    ]).det(method="domain-ge")
    return sp.sign(determinant)


def corrected_plane(N, state):
    A = 62 * N + 1
    a = -Fraction(128, 961) + Fraction(270600, 923521 * A)
    rho = Fraction(16 * N * N, A)
    b = (rho - Fraction(4356, 923521)
         + Fraction(18384432, 887503681 * A))
    x2 = -a * state[1] - b * state[0]
    residual_over_h = Fraction(state[2] - x2, state[0])
    return [state[0], state[1], x2], residual_over_h


def check_formal_factor_through_p2():
    e, z = sp.symbols("e z")
    p0, p1, p2 = (sp.Function(name)(z) for name in ("p0", "p1", "p2"))
    A = 1 / e
    n = sp.Rational(2, 31) * (A - 1)
    p = A + p0 + e * p1 + e ** 2 * p2
    theta = lambda value: sp.expand(z * sp.diff(value, z))
    a = A - 1 + z - p
    b = sp.expand(-2 * n * z - theta(a) - p * a)
    residual = sp.expand(theta(b) + p * b - n * n * z)

    expected_p0 = sp.Rational(1089, 961) * z - 1
    expected_p1 = -sp.Rational(132, 923521) * z * (1089 * z + 961)
    expected_p2 = (sp.Rational(4, 887503681) * z
                   * (45064998 * z ** 2 + 76396617 * z + 923521))
    assert sp.solve(residual.coeff(e, -2), p0)[0] == expected_p0
    r1 = sp.expand(residual.subs(p0, expected_p0).doit())
    assert sp.simplify(sp.solve(r1.coeff(e, -1), p1)[0] - expected_p1) == 0
    r2 = sp.expand(r1.subs(p1, expected_p1).doit())
    assert sp.simplify(sp.solve(r2.coeff(e, 0), p2)[0] - expected_p2) == 0

    substitutions = {p0: expected_p0, p1: expected_p1,
                     p2: expected_p2, z: 1}
    a_series = sp.expand(a.subs(substitutions).doit())
    b_series = sp.expand(b.subs(substitutions).doit())
    assert a_series.coeff(e, 0) == -sp.Rational(128, 961)
    assert a_series.coeff(e, 1) == sp.Rational(270600, 923521)
    assert b_series.coeff(e, 1) == sp.Rational(22078516, 887503681)
    assert (b_series.coeff(e, 1) - sp.Rational(4, 961)
            == sp.Rational(18384432, 887503681))


def check_instability():
    # The exact determinant is positive, while the A^-1 plane is negative,
    # at these ordinary phases.  Small state error is not a sign certificate.
    for N in (10, 20, 50, 100, 1000):
        state = exact_endpoint_state(N)
        plane, residual = corrected_plane(N, state)
        assert hankel_sign(N, state) == 1
        assert hankel_sign(N, plane) == -1
        assert abs(residual) < Fraction(1, 100000)

    # At the narrow-window hits the same correction happens to repair the sign
    # and reduces the transverse state error by about five orders of magnitude.
    bounds = {
        3184: (Fraction(7, 10**13), Fraction(8, 10**13)),
        4317: (Fraction(3, 10**13), Fraction(5, 10**13)),
    }
    for N, (lower, upper) in bounds.items():
        state = exact_endpoint_state(N)
        plane, residual = corrected_plane(N, state)
        assert hankel_sign(N, state) == 1
        assert hankel_sign(N, plane) == 1
        assert lower < abs(residual) < upper


if __name__ == "__main__":
    check_formal_factor_through_p2()
    check_instability()
    print("Note 1988 finite slow-plane instability audit: PASS")
