#!/usr/bin/env python3
"""Check the sharp normal-cone cutoff and its separation from Hermite T_D."""

from __future__ import annotations

import math

import sympy as sp


def largest_order(n: int, degree: int) -> int:
    columns = math.comb(degree + n + 1, n + 1)
    order = 1
    while math.comb(order + n - 1, n) < columns:
        order += 1
    return order - 1


def audit(max_degree: int = 10, max_arity: int = 4):
    z, c = sp.symbols("z c")
    derivative_checks = []
    for degree in range(1, max_degree + 1):
        difference = c * z ** (degree + 1)
        for order in range(degree + 1):
            assert sp.diff(difference, z, order).subs(z, 0) == 0
        first_changed = sp.diff(difference, z, degree + 1).subs(z, 0)
        assert first_changed == c * math.factorial(degree + 1)
        derivative_checks.append((degree, str(first_changed)))

    separations = []
    for arity in range(1, max_arity + 1):
        first = None
        for degree in range(1, 500):
            order = largest_order(arity, degree)
            if order > degree + 1:
                first = (degree, order)
                break
        assert first is not None
        separations.append((arity, *first))

    return {
        "sharp_derivative_checks": derivative_checks,
        "first_T_greater_than_D_plus_1": separations,
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: normal symbols stop at degree-bounded jets before the superlinear window")
