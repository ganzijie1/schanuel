#!/usr/bin/env python3
"""Exact audit of Note 1986, including its actual-solution no-go."""

from fractions import Fraction
import math
import sympy as sp


def build_finite_quartic(N):
    n, A, D = 4 * N, 62 * N + 1, 114 * N
    t = sp.symbols("t")
    moments = [sp.eye(3)[:, i] for i in range(3)]
    for k in range(5):
        polynomial = sp.Poly(sp.expand((t + 1) ** k * (t - n) ** 2), t)
        value = -(A - 1) * moments[k + 2]
        for (power,), coefficient in polynomial.terms():
            value -= coefficient * moments[power]
        moments.append(sp.expand(value))
    corrected = [moments[k] + moments[k + 1] / D for k in range(7)]
    X0, X1, X2 = sp.symbols("X0 X1 X2")
    state = sp.Matrix([X0, X1, X2])
    entries = [vector.dot(state) for vector in corrected]
    quartic = sp.factor(sp.Matrix([
        [entries[i + j] for j in range(4)] for i in range(4)
    ]).det())
    return A, (X0, X1, X2), quartic


def check_formal_fast_factor():
    e, z = sp.symbols("e z")
    kappa = sp.Rational(2, 31)
    p0 = sp.Function("p0")(z)
    p1 = sp.Function("p1")(z)
    A = 1 / e
    n = kappa * (A - 1)
    p = A + p0 + e * p1
    S = A - 1 + z
    theta = lambda value: sp.expand(z * sp.diff(value, z))
    a = S - p
    b = sp.expand(-2 * n * z - theta(a) - p * a)
    residual = sp.expand(theta(b) + p * b - n * n * z)

    coefficient_minus_two = sp.expand(residual).coeff(e, -2)
    expected_p0 = sp.Rational(1089, 961) * z - 1
    assert sp.solve(coefficient_minus_two, p0)[0] == expected_p0

    coefficient_minus_one = sp.expand(
        residual.subs(p0, expected_p0)
    ).coeff(e, -1)
    expected_p1 = -sp.Rational(132, 923521) * z * (1089 * z + 961)
    assert sp.simplify(sp.solve(coefficient_minus_one, p1)[0] - expected_p1) == 0

    a_series = sp.expand(a.subs({p0: expected_p0, p1: expected_p1, z: 1}).doit())
    assert a_series.coeff(e, 0) == -sp.Rational(128, 961)

    b_series = sp.expand(b.subs({p0: expected_p0, p1: expected_p1, z: 1}).doit())
    assert b_series.coeff(e, -1) == sp.Rational(4, 961)
    assert b_series.coeff(e, 0) == -sp.Rational(12044, 923521)


def check_binary_coefficient_positivity():
    N = sp.symbols("N", positive=True, integer=True)
    A, variables, quartic = build_finite_quartic(N)
    X0, X1, X2 = variables
    rho = 16 * N ** 2 / A
    a0 = -sp.Rational(128, 961)
    b0 = rho - sp.Rational(4356, 923521)
    binary = sp.Poly(
        sp.factor(quartic.subs(X2, -a0 * X1 - b0 * X0)), X0, X1
    )
    assert [monomial for monomial, _ in binary.terms()] == [
        (4, 0), (3, 1), (2, 2), (1, 3), (0, 4)
    ]

    j = sp.symbols("j", nonnegative=True, integer=True)
    for _, coefficient in binary.terms():
        numerator, denominator = sp.fraction(sp.cancel(coefficient))
        assert denominator.subs(N, 1) > 0
        shifted = sp.Poly(sp.expand(numerator.subs(N, j + 1)), j)
        assert all(value > 0 for value in shifted.all_coeffs())


def exact_endpoint_state(N):
    """Return a common-denominator integer copy of theta^j h_N(1), j=0,1,2.

    If C=(A)_n, the coefficient of z^r in C h_N is
    (-1)^r binom(n,r)^2 (A+r)_(n-r).  The term recurrence below is exact,
    and therefore avoids every numerical-tail or cancellation question.
    """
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
    """Use the finite 2F2 ODE to extend m_j=theta^j h(1) through j=7."""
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


def determinant4(entries):
    return int(sp.Matrix([
        [entries[i + j] for j in range(4)] for i in range(4)
    ]).det(method="domain-ge"))


def check_exact_counterexamples():
    """Certify that the proposed avoidance of the negative-root window is false."""
    a0 = -Fraction(128, 961)
    for N in (3184, 4317):
        A, D = 62 * N + 1, 114 * N
        initial = exact_endpoint_state(N)
        u = Fraction(initial[1], initial[0])
        assert Fraction(-59, 1000) < u < Fraction(-58, 1000)

        moments = extend_moments(N, initial)
        corrected = [D * moments[j] + moments[j + 1] for j in range(7)]
        actual_det = determinant4(corrected)
        assert actual_det > 0

        b0 = Fraction(16 * N * N, A) - Fraction(4356, 923521)
        plane_x2 = -a0 * initial[1] - b0 * initial[0]
        plane_moments = extend_moments(N, [initial[0], initial[1], plane_x2])
        plane_corrected = [
            D * plane_moments[j] + plane_moments[j + 1] for j in range(7)
        ]
        plane_det = sp.Matrix([
            [plane_corrected[i + j] for j in range(4)] for i in range(4)
        ]).det(method="domain-ge")
        assert plane_det < 0

        residual_over_h = (
            Fraction(initial[2], initial[0]) + a0 * u + b0
        )
        if N == 3184:
            assert Fraction(-18, 10**9) < residual_over_h < Fraction(-17, 10**9)
        else:
            assert Fraction(-13, 10**9) < residual_over_h < Fraction(-12, 10**9)


if __name__ == "__main__":
    check_formal_fast_factor()
    check_binary_coefficient_positivity()
    check_exact_counterexamples()
    print("Note 1986 corrected slow-plane audit: PASS")
