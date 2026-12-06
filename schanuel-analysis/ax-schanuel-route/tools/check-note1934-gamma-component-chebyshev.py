#!/usr/bin/env python3
"""Exact audit of the conjugated Gamma-component row system."""

from math import comb

import sympy as sp


def audit():
    u, x = sp.symbols("u x", positive=True)
    n_scale = 1
    h, g, length = 2, 4, 59

    def operator(poly, c_parameter):
        return sp.expand(-u * (1 - u) * sp.diff(poly, u)
                         + (c_parameter - 1 + u) * poly)

    for c_parameter in (length + 1, 2 * length + 1):
        rows = [sp.Integer(1)]
        for m in range(g + h - 1):
            rows.append(sp.expand(operator(rows[-1], c_parameter)
                                  + m * rows[-1]))

        # Coefficient recurrence and positivity.
        for m in range(len(rows) - 1):
            for degree in range(m + 2):
                left = rows[m + 1].coeff(u, degree)
                right = ((c_parameter - 1 + m - degree)
                         * rows[m].coeff(u, degree)
                         + degree * rows[m].coeff(u, degree - 1))
                assert left == right
                assert left > 0
                closed = (sp.factorial(m + 1) / sp.factorial(m + 1 - degree)
                          * sp.rf(c_parameter - 1, m + 1 - degree))
                assert left == closed

        packet = [sp.expand(sum(comb(h, ell) * rows[k + ell]
                                for ell in range(h + 1)))
                  for k in range(g)]
        for nodes in ((sp.Rational(1, 7), sp.Rational(1, 5),
                       sp.Rational(1, 3), sp.Rational(1, 2)),
                      (sp.Rational(1, 60), sp.Rational(1, 30),
                       sp.Rational(1, 10), sp.Rational(2, 3))):
            matrix = sp.Matrix([[poly.subs(u, node) for node in nodes]
                                for poly in packet])
            assert matrix.det() > 0

        # Direct conjugation on representative rising-factorial orders.
        theta = lambda expression: sp.expand(x * sp.diff(expression, x))
        c = c_parameter - length
        seed = x ** c / (1 + x)
        for m in range(g + h):
            direct = seed
            for offset in reversed(range(m)):
                # Operators commute, so either order is valid; this order
                # mirrors repeated application to an expression.
                direct = theta(direct) + (length + offset) * direct
            conjugated = sp.simplify(seed * rows[m].subs(u, 1 / (1 + x)))
            assert sp.simplify(direct - conjugated) == 0


if __name__ == "__main__":
    audit()
    print("Note 1934 Gamma-component Chebyshev system: PASS")
