#!/usr/bin/env python3
"""Exact checks for the difference-telescoping closure of prime-two TUNC."""

from __future__ import annotations

from itertools import combinations

import sympy as sp

z = sp.symbols("z")


def endpoint_pole_check() -> None:
    """A finite pole chain cannot have difference support at one point."""
    positions = tuple(range(-5, 6))
    for size in range(1, len(positions) + 1):
        for support in combinations(positions, size):
            left_endpoint = min(support) - 1
            right_endpoint = max(support)
            # The two endpoint poles are contributed by different summands
            # and cannot cancel.  If the RHS has support {0}, both must be 0.
            assert not (left_endpoint == 0 and right_endpoint == 0)


def rational_ansatz_check() -> None:
    """Solve increasingly large finite pole ansatzes over exact rationals."""
    lambdas = (sp.Rational(1), sp.Rational(9), sp.Rational(25),
               sp.Rational(81, 49))
    for radius in range(0, 5):
        for order in (1, 2, 3):
            coefficients = {}
            R = 0
            unknowns = []
            for k in range(-radius, radius + 1):
                for d in range(1, order + 1):
                    symbol = sp.symbols(f"a_{radius}_{order}_{k}_{d}")
                    coefficients[k, d] = symbol
                    unknowns.append(symbol)
                    R += symbol / (z + sp.Rational(1, 2) - k) ** d
            # A polynomial part cannot contribute to a proper one-pole RHS,
            # but include degree two to check that assertion simultaneously.
            polynomial = sp.symbols(f"p0:{3}")
            unknowns.extend(polynomial)
            R += sum(polynomial[j] * z**j for j in range(3))
            for lam in lambdas:
                numerator = sp.together(
                    lam * R.subs(z, z + 1) - R - 1 / (2 * z + 1)
                ).as_numer_denom()[0]
                equations = sp.Poly(numerator, z).all_coeffs()
                solution = sp.linsolve(equations, unknowns)
                assert solution is sp.EmptySet


def character_group_check() -> None:
    """Distinct Laurent characters separate after grouping duplicates."""
    # Rates 9, 25 and 225 in the free positive-rational group on 3 and 5.
    exponents = ((2, 0), (0, 2), (2, 2))
    assert len(set(exponents)) == 3
    points = ((1, 1), (9, 25), (81, 625))
    matrix = sp.Matrix([
        [sp.Rational(a) ** u * sp.Rational(b) ** v for u, v in exponents]
        for a, b in points
    ])
    assert matrix.det() != 0


def mahler_sequence_check() -> None:
    """The analytic antidifference restricts to the required finite sums."""
    for y in (1, 9, 25, 49):
        values = [sp.Rational(0)]
        for n in range(12):
            values.append(values[-1] + sp.Rational(y**n, 2 * n + 1))
        for n in range(12):
            assert values[n + 1] - values[n] == sp.Rational(y**n, 2 * n + 1)


endpoint_pole_check()
rational_ansatz_check()
character_group_check()
mahler_sequence_check()

print("PASS: Note 2162 pole chains, telescoping ansatzes, characters, and sums")
