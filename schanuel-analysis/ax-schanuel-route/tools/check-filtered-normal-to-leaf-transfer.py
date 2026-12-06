#!/usr/bin/env python3
"""Exact finite audit for the filtered normal-to-leaf transfer (Note 1508)."""

from __future__ import annotations

from math import gcd, prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def primes_upto(n: int) -> list[int]:
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, int(p**0.5) + 1))]


def vp(n: int, p: int) -> int:
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def layer_modulus(T: int, r: int) -> int:
    return prod(primes_upto((T - 1) // r))


def unit_rees_matrix(a: list[int]) -> sp.Matrix:
    R = len(a)
    A = sp.zeros(R)
    for i, value in enumerate(a):
        A[i, i] = value
        if i + 1 < R:
            A[i, i + 1] = 1
    return A


def audit(T: int, R: int) -> None:
    a = [layer_modulus(T, r) for r in range(1, R + 1)]

    # A premature row collapse retains only the gcd, hence only M_R.
    row_content = gcd(*a)
    assert row_content == a[-1]

    # The equal-rank filtered lift retains the product.
    A = unit_rees_matrix(a)
    determinant = int(A.det())
    assert determinant == prod(a)
    if R > 1:
        unit_minor = A.extract(range(R - 1), range(1, R)).det()
        assert unit_minor == 1

    # Exact Smith form: R-1 units and the determinant.
    S = smith_normal_form(A, domain=ZZ)
    diagonal = [abs(int(S[i, i])) for i in range(R)]
    assert diagonal == [1] * (R - 1) + [determinant]

    for p in primes_upto(T):
        m = min(R, (T - 1) // p)
        assert vp(determinant, p) == m
        assert vp(row_content, p) == (1 if p * R < T else 0)


def check_symbolic_rees() -> None:
    t, a1, a2, a3, a4 = sp.symbols("t a1 a2 a3 a4")
    A = sp.diag(a1, a2, a3, a4)
    for i in range(3):
        A[i, i + 1] = t
    assert sp.expand(A.det()) == a1 * a2 * a3 * a4
    assert A.extract(range(3), range(1, 4)).det() == t**3


def main() -> None:
    check_symbolic_rees()
    for T in (12, 25, 60, 120):
        for R in range(1, min(8, (T - 1) // 2) + 1):
            audit(T, R)
    print("PASS: row gcd loss, filtered determinant sum, and cyclic Rees transfer")


if __name__ == "__main__":
    main()
