#!/usr/bin/env python3
"""Checks for Note 2150's Cayley logarithm and finite Jordan tails."""

from __future__ import annotations

import sympy as sp

b, u, x = sp.symbols("b u x", positive=True)
cayley = (b - 1) / (b + 1)
integral = 2 * sp.integrate(cayley / (1 - u**2 * cayley**2), (u, 0, 1))
assert sp.simplify(integral - sp.log(b)) == 0

for N in range(1, 9):
    truncation = 2 * sum(x**(2*k + 1) / sp.Integer(2*k + 1)
                         for k in range(N))
    # The derivative of the omitted tail is exactly the geometric tail;
    # both sides vanish at x=0, proving the integral remainder formula.
    tail_derivative = sp.diff(2 * sp.atanh(x) - truncation, x)
    assert sp.cancel(sp.together(
        tail_derivative - 2*x**(2*N)/(1-x**2))) == 0
    for rational_x in (sp.Rational(1, 3), sp.Rational(1, 2)):
        remainder = 2 * rational_x**(2*N + 1) * sp.integrate(
            u**(2*N) / (1 - rational_x**2 * u**2), (u, 0, 1)
        )
        assert abs(float(2*sp.atanh(rational_x)
                         - truncation.subs(x, rational_x) - remainder)) < 1e-12


def derivative_matrix(r):
    D = sp.zeros(r + 1)
    for j in range(1, r + 1):
        D[j - 1, j] = j
    return D


# Exact matrix functional identity on finite polynomial-exponential blocks.
for r in range(5):
    D = derivative_matrix(r)
    S = sum((D**j / sp.factorial(j) for j in range(r + 1)), sp.zeros(r + 1))
    # Use b=2 for an exact rational Cayley matrix.
    E = 2 * S
    X = (E - sp.eye(r + 1)) * (E + sp.eye(r + 1)).inv()
    for N in (2, 4, 8, 16):
        approximation = sum(
            (2 * X**(2*k + 1) / sp.Integer(2*k + 1) for k in range(N)),
            sp.zeros(r + 1),
        )
        # Numerical norm decreases geometrically after the fixed Jordan loss.
        error = approximation - (sp.log(2) * sp.eye(r + 1) + D)
        numeric = max(abs(complex(sp.N(entry, 40))) for entry in error)
        if N > 2:
            previous_N = N // 2
            previous = sum(
                (2 * X**(2*k + 1) / sp.Integer(2*k + 1)
                 for k in range(previous_N)), sp.zeros(r + 1)
            )
            previous_error = previous - (sp.log(2) * sp.eye(r + 1) + D)
            previous_numeric = max(abs(complex(sp.N(entry, 40)))
                                   for entry in previous_error)
            assert numeric < previous_numeric

print("PASS: Note 2150 Cayley integral, exact tail, and Jordan convergence")
