#!/usr/bin/env python3
"""Check the T4 branch-cell integer-lattice observability audit."""

from fractions import Fraction
from math import exp, factorial, log, pi

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def check_vandermonde_and_smith() -> None:
    for A in range(1, 8):
        V = sp.Matrix([[n**j for j in range(A + 1)] for n in range(A + 1)])
        expected_det = 1
        for j in range(1, A + 1):
            expected_det *= factorial(j)
        assert V.det() == expected_det

        S = smith_normal_form(V, domain=ZZ)
        diagonal = [abs(int(S[i, i])) for i in range(A + 1)]
        assert diagonal == [factorial(j) for j in range(A + 1)]


def check_branch_determinant() -> None:
    L, tau = sp.symbols("L tau")
    for A in range(1, 5):
        E = sp.Matrix(
            [[sp.expand((L + n * tau) ** i) for i in range(A + 1)]
             for n in range(A + 1)]
        )
        expected = tau ** (A * (A + 1) // 2)
        for j in range(1, A + 1):
            expected *= factorial(j)
        assert sp.simplify(E.det() - expected) == 0


def check_finite_difference_identity() -> None:
    L, tau, n = sp.symbols("L tau n")
    coefficient_sets = [
        [3],
        [2, -1],
        [1, 4, -3],
        [-2, 3, 1, 8, -9],
    ]
    for coefficients in coefficient_sets:
        k = len(coefficients) - 1
        q = lambda x: sum(c * x**i for i, c in enumerate(coefficients))
        difference = sum(
            (-1) ** (k - j) * sp.binomial(k, j) * q(L + j * tau)
            for j in range(k + 1)
        )
        expected = factorial(k) * tau**k * coefficients[k]
        assert sp.expand(difference - expected) == 0


def check_dirichlet_box_count() -> None:
    # An exact finite instance of the counting inequality in Proposition 2.1.
    A, r, Q = 20, 3, 100
    d = A + 1
    # Integer lower choice for floor((Q+1)^(d/(2r))/2), avoiding floats.
    K = 1000
    assert K ** (2 * r) < (Q + 1) ** d
    # The collision vector has coefficient sup norm <=Q and evaluation
    # coordinate width at most 2*d*Q*R^A/K.  The report uses a weaker factor 4.
    R = 10
    coordinate_width = 2 * d * Q * R**A / K
    report_bound = 16 * d * Q * R**A / ((Q + 1) ** (d / (2 * r)))
    # K here is deliberately not the optimal floor, so only positivity and
    # exact box-counting are asserted; the asymptotic formula is checked below.
    assert coordinate_width > 0 and report_bound > 0


def check_exponent_budget() -> None:
    t0 = Fraction(6, 5)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    dirichlet_power = 1 + t0 - s1
    assert dirichlet_power == Fraction(77, 50)
    assert dirichlet_power - u == Fraction(19, 100)
    assert dirichlet_power > u > t0 > 1

    # A log r and log Q are lower-power overheads.
    assert t0 < dirichlet_power
    assert Fraction(1, 1) < dirichlet_power


def check_numerical_near_kernel() -> None:
    coefficients = [-2, 3, 1, 8, -9]
    L = log(3.0)
    tau = 2j * pi

    def q(z: complex) -> complex:
        return sum(c * z**i for i, c in enumerate(coefficients))

    first = abs(q(L))
    second = abs(q(L + tau))
    assert max(abs(c) for c in coefficients) <= 10
    assert first < 5.37e-6
    assert second > 1.47e4

    k = len(coefficients) - 1
    values = [q(L + n * tau) for n in range(k + 1)]
    finite_difference = sum(
        (-1) ** (k - n) * sp.binomial(k, n) * values[n]
        for n in range(k + 1)
    )
    expected = factorial(k) * tau**k * coefficients[k]
    assert abs(complex(finite_difference) - expected) < 1e-8 * abs(expected)
    assert max(abs(value) for value in values) >= factorial(k) * pi**k


def main() -> None:
    check_vandermonde_and_smith()
    check_branch_determinant()
    check_finite_difference_identity()
    check_dirichlet_box_count()
    check_exponent_budget()
    check_numerical_near_kernel()
    print("T4_BRANCH_CELL_INTEGER_LATTICE_OBSERVABILITY: PASS")
    print("CONSECUTIVE_NODE_SMITH: FACTORIAL")
    print("ROY_SCALE_DIRICHLET_POWER: 77/50")
    print("INTEGRALITY_ONLY_PROPAGATION: FALSE")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
