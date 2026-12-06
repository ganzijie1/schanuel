#!/usr/bin/env python3
"""Check the quantitative interface (and non-interface) of Note 1557."""

from __future__ import annotations

from itertools import product
from math import factorial, log

import sympy as sp


def adjugate_bound(A: sp.Matrix) -> None:
    s = A.rows
    assert A.cols == s and abs(int(A.det())) == 1
    H = max(1, *(abs(int(x)) for x in A))
    inverse = A.inv()
    inverse_height = max(abs(int(x)) for x in inverse)
    assert inverse_height <= factorial(s - 1) * H ** (s - 1)


def audit_adjugate_bound() -> None:
    # Exhaustive 2 by 2 box and a representative 3 by 3 family.
    for entries in product(range(-3, 4), repeat=4):
        A = sp.Matrix(2, 2, entries)
        if abs(int(A.det())) == 1:
            adjugate_bound(A)
    for a, b, c in product(range(-4, 5), repeat=3):
        adjugate_bound(sp.Matrix([[1, a, b], [0, 1, c], [0, 0, 1]]))


def audit_unimodular_height_obstruction() -> None:
    previous = -1.0
    for M in (1, 2, 10, 10**3, 10**6):
        A = sp.Matrix([[1, M], [0, 1]])
        assert A.det() == 1 and A.inv() == sp.Matrix([[1, -M], [0, 1]])
        height = log(max(abs(int(x)) for x in A.inv()))
        assert height >= previous
        previous = height


def audit_order_does_not_bound_height() -> None:
    z = sp.symbols("z")
    for T in range(1, 8):
        heights = []
        for M in (1, 7, 10**4):
            f = z**T + M * z ** (T + 1)
            poly = sp.Poly(f, z)
            assert min(m[0] for m, coeff in poly.terms() if coeff) == T
            assert poly.coeff_monomial(z**T) == 1
            heights.append(log(max(abs(int(c)) for c in poly.all_coeffs())))
        assert heights[0] < heights[-1]


def audit_philippon_reduction() -> None:
    # If R<=S and S>=2*C*tau*delta^k, the exact criterion follows.
    for C, tau, delta, k, S in product(
        range(1, 4), range(1, 5), range(1, 5), range(0, 4), range(1, 300)
    ):
        if S < 2 * C * tau * delta**k:
            continue
        for R in (0, S // 2, S):
            lhs = S ** (k + 2)
            rhs = C * tau * delta**k * (S ** (k + 1) + R ** (k + 1))
            assert lhs >= rhs


def main() -> None:
    audit_adjugate_bound()
    audit_unimodular_height_obstruction()
    audit_order_does_not_bound_height()
    audit_philippon_reduction()
    print("PASS: a raw unit minor plus entry height gives the adjugate bound")
    print("PASS: Fitting primitivity/order alone gives no inverse or coefficient-height bound")
    print("PASS: the simplified Philippon surplus implies the full numerical inequality")


if __name__ == "__main__":
    main()
