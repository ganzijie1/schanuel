#!/usr/bin/env python3
"""Symbolic audit of the invariant-first two-branch Hankel template."""

from itertools import permutations
import sympy as sp


def determinant_coefficients(entries, degree):
    """Coefficients through `degree` for a 4 by 4 matrix of polynomials."""
    coefficients = [sp.Integer(0)] * (degree + 1)
    for permutation in permutations(range(4)):
        inversions = sum(
            permutation[a] > permutation[b]
            for a in range(4) for b in range(a + 1, 4)
        )
        sign = -1 if inversions % 2 else 1
        product = [sp.Integer(1)]
        for row, column in enumerate(permutation):
            factor = entries[row][column]
            new = [sp.Integer(0)] * min(degree + 1, len(product) + len(factor) - 1)
            for i, left in enumerate(product):
                for j, right in enumerate(factor):
                    if i + j <= degree:
                        new[i + j] += left * right
            product = new
        for k, value in enumerate(product):
            coefficients[k] += sign * value
    return [sp.factor(value) for value in coefficients]


def check_theta_recurrence():
    """Derive the common first correction of all seven Bessel moments."""
    j, sigma, delta = sp.symbols("j sigma delta", nonzero=True)
    alpha = -sigma * sp.I * (sp.Rational(1, 16) + j * (j - 2) / 4)
    alpha_next = alpha.subs(j, j + 1)
    recurrence = alpha - sigma * sp.I * (j - sp.Rational(1, 2)) / 2
    assert sp.simplify(alpha_next - recurrence) == 0

    # Applying (1+theta/D), D=delta*t^2, adds sigma*i/(delta*t).
    beta = sp.simplify(alpha + sigma * sp.I / delta)
    expected = sigma * sp.I * (
        1 / delta - sp.Rational(1, 16) - j * (j - 2) / 4
    )
    assert sp.simplify(beta - expected) == 0


def check_two_branch_determinant():
    epsilon, c, u, p, q = sp.symbols("epsilon c u p q", nonzero=True)

    def entry(moment):
        constant = sp.Integer(0)
        linear = sp.Integer(0)
        for sigma, weight in ((1, p * u), (-1, q / u)):
            base = weight * (sigma * sp.I) ** moment
            constant += base
            linear += base * sigma * sp.I * (
                c - sp.Rational(1, 4) * moment * (moment - 2)
            )
        return [sp.expand(constant), sp.expand(linear)]

    matrix = [[entry(row + column) for column in range(4)] for row in range(4)]
    coefficients = determinant_coefficients(matrix, 2)
    assert sp.simplify(coefficients[0]) == 0
    assert sp.simplify(coefficients[1]) == 0
    assert sp.simplify(coefficients[2] - 64 * p ** 2 * q ** 2) == 0

    # Arbitrary bounded O(epsilon^2) errors in the seven moments cannot alter
    # the first nonzero coefficient.
    errors = sp.symbols("r0:7")
    perturbed = [
        [entry(row + column) + [errors[row + column]]
         for column in range(4)]
        for row in range(4)
    ]
    robust = determinant_coefficients(perturbed, 2)
    assert all(sp.simplify(left - right) == 0
               for left, right in zip(robust, coefficients))

    # For J_0(2t), each exponential branch has amplitude 1/(2 sqrt(pi)).
    # Thus 64*C^4=4/pi^2, the leading coefficient of Note 1980's SOS.
    C = 1 / (2 * sp.sqrt(sp.pi))
    assert sp.simplify(64 * C ** 4 - 4 / sp.pi ** 2) == 0


def check_only_quadratic_jet_matters():
    """At first nonzero order, constant/linear branch corrections cancel."""
    u, p, q = sp.symbols("u p q", nonzero=True)
    ap, bp, cp, am, bm, cm = sp.symbols("ap bp cp am bm cm")

    def entry(moment):
        plus = p * u * sp.I ** moment
        minus = q / u * (-sp.I) ** moment
        return [
            sp.expand(plus + minus),
            sp.expand(plus * (ap + bp * moment + cp * moment ** 2)
                      + minus * (am + bm * moment + cm * moment ** 2)),
        ]

    matrix = [[entry(row + column) for column in range(4)] for row in range(4)]
    coefficients = determinant_coefficients(matrix, 2)
    assert sp.simplify(coefficients[0]) == 0
    assert sp.simplify(coefficients[1]) == 0
    assert sp.simplify(coefficients[2] - 1024 * cp * cm * p ** 2 * q ** 2) == 0


if __name__ == "__main__":
    check_theta_recurrence()
    check_two_branch_determinant()
    check_only_quadratic_jet_matters()
    print("Note 1991 two-branch Hankel template audit: PASS")
