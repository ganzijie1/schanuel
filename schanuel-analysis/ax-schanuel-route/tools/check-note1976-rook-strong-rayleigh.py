#!/usr/bin/env python3
"""Exact audit for Note 1976's rook/polarization representation and no-go."""

from itertools import combinations
from math import comb, factorial

import sympy as sp


def falling(x, k):
    answer = 1
    for j in range(k):
        answer *= x - j
    return answer


def elementary(variables, k):
    return sum((sp.prod(choice) for choice in combinations(variables, k)),
               sp.Integer(0))


def euler_hankel(polynomial, z, order):
    values = []
    current = sp.expand(polynomial)
    for _ in range(2 * order - 1):
        values.append(current.subs(z, 1))
        current = sp.expand(z * sp.diff(current, z))
    return sp.factor(sp.Matrix(order, order,
                               lambda i, j: values[i + j]).det())


def check_decorated_rook_polarization():
    z = sp.symbols("z")
    for n in range(1, 7):
        variables = sp.symbols(f"y0:{n}")
        for x in range(n, n + 4):
            rook = [comb(n, k) * comb(x, k) * factorial(k)
                    for k in range(n + 1)]
            decorated = sum(rook[k] * elementary(variables, k)
                            for k in range(n + 1))
            diagonal = sp.expand(decorated.subs({y: z for y in variables}))
            reflected_f = sum(comb(n, k) ** 2 * falling(x, k) * z ** k
                              for k in range(n + 1))
            assert diagonal == reflected_f
            for k in range(n + 1):
                assert rook[k] == comb(n, k) * comb(x, k) * factorial(k)


def check_adjacent_deleted_column_mixture():
    # Deleting one right vertex changes K_(n,x) to K_(n,x-1), exactly
    # the adjacent polynomial in Note 1974.
    for n in range(1, 9):
        for x in range(n, n + 4):
            for k in range(n + 1):
                lhs = 26 * falling(x, k) + 33 * falling(x - 1, k)
                rhs = falling(x, k) * (59 * x - 33 * k) // x
                assert lhs == rhs


def check_edge_matching_polynomial_is_not_strongly_rayleigh():
    y1, y2, y3 = sp.symbols("y1 y2 y3")
    # Edge-subset matching generator of the three-edge path.
    edge_matching = 1 + y1 + y2 + y3 + y1 * y3
    rayleigh_13 = (sp.diff(edge_matching, y1) * sp.diff(edge_matching, y3)
                   - edge_matching * sp.diff(edge_matching, y1, y3))
    assert sp.expand(rayleigh_13) == -y2


def check_strong_rayleigh_does_not_determine_h4():
    z = sp.symbols("z")
    plus = [sp.Rational(1, 3), sp.Rational(2, 3),
            sp.Rational(3, 2), sp.Rational(5, 2)]
    minus = [sp.Rational(2, 5), sp.Rational(3, 5),
             sp.Rational(9, 5), sp.Rational(11, 5)]
    q_plus = sp.prod(z - root for root in plus)
    q_minus = sp.prod(z - root for root in minus)
    # Reflections have only negative roots and strictly positive coefficients;
    # their polarizations are therefore strongly Rayleigh.
    for q in (q_plus, q_minus):
        reflected = sp.Poly(sp.expand(q.subs(z, -z)), z)
        assert all(coefficient > 0 for coefficient in reflected.all_coeffs())
    assert euler_hankel(q_plus, z, 4) == sp.Rational(79775, 54)
    assert euler_hankel(q_minus, z, 4) == -sp.Rational(20705328, 78125)


if __name__ == "__main__":
    check_decorated_rook_polarization()
    check_adjacent_deleted_column_mixture()
    check_edge_matching_polynomial_is_not_strongly_rayleigh()
    check_strong_rayleigh_does_not_determine_h4()
    print("Note 1976 rook/strong-Rayleigh audit: PASS")
