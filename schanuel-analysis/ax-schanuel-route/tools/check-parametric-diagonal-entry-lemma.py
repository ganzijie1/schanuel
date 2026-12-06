#!/usr/bin/env python3
"""Exact tests of the parametric alternating-polynomial entry lemma."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1)**(k-j)*comb(k, j)*j**n for j in range(k+1)) // factorial(k)


def eta(A: int, beta: int) -> int:
    if beta < 0:
        return 0
    if A == 0:
        return int(beta == 0)
    return (-1)**beta*comb(A+beta-1, A-1)


def coefficient_closed(kind: tuple[int, int, int], d: int, k: int) -> Fraction:
    A, radial, v = kind
    ell = d-A-k
    if ell < v or ell < 0:
        return Fraction()
    hermite = Fraction(factorial(v)*stirling2(ell, v), factorial(ell))
    return hermite*sum(comb(radial, alpha)*2**(radial-alpha)
                         * eta(A, k-radial-alpha-ell)
                         for alpha in range(radial+1))


def coefficient_original(kind: tuple[int, int, int], d: int, k: int) -> Fraction:
    A, radial, v = kind
    answer = Fraction()
    for alpha in range(radial+1):
        for ell in range(v, k+1):
            beta = k-radial-alpha-ell
            if beta < 0 or d != A+radial+alpha+beta+2*ell:
                continue
            if A == 0 and beta:
                continue
            answer += Fraction(comb(radial, alpha)*2**(radial-alpha)
                               * eta(A, beta)*factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


def source_multiplier(u: int, h: int) -> Fraction:
    if u == 0:
        return Fraction(h == 0)
    return Fraction(factorial(u)*stirling2(u+h, u), factorial(u+h))


def source_change(B: int, level: int) -> sp.Matrix:
    return sp.Matrix(B, B, lambda i, j: (
        sp.Rational(source_multiplier(j, i-j).numerator,
                    source_multiplier(j, i-j).denominator)
        if 0 <= i-j <= level else 0))


def normalized_entry(B: int, level: int, q: int, d: int, output_u: int,
                     kind: tuple[int, int, int]) -> sp.Rational:
    inverse = source_change(B, level).inv()
    answer = sp.Rational(0)
    for input_u in range(B):
        k = q-input_u
        raw = sum((source_multiplier(input_u, h)
                   * coefficient_closed(kind, d, k-h)
                   for h in range(min(level, k)+1)), Fraction())
        answer += sp.Rational(raw.numerator, raw.denominator)*inverse[input_u, output_u]
    return sp.factor(answer)


def adjacent_increment(B: int, level: int, q: int, d: int, output_u: int,
                       kind: tuple[int, int, int]) -> sp.Rational:
    return sp.factor(normalized_entry(B, level+1, q, d, output_u, kind)
                     - normalized_entry(B, level, q, d, output_u, kind))


if __name__ == "__main__":
    # First verify the eliminated one-sum formula against the original sum.
    for A in range(1, 5):
        for radial in range(3):
            for v in range(3):
                kind = (A, radial, v)
                for d in range(1, 16):
                    for k in range(12):
                        assert coefficient_original(kind, d, k) == \
                               coefficient_closed(kind, d, k)

    # Stable diagonal chamber: beta stays nonnegative for every contributing
    # term.  The positive binomial packet of order A must annihilate both a
    # normalized page and its adjacent corrected-WI increment.
    B, q0, output_u = 8, 30, 1
    checked = nonzero_pages = nonzero_jumps = 0
    for A in range(1, 5):
        d0 = q0+A
        for radial in range(3):
            for v in range(3):
                kind = (A, radial, v)
                for level in (0, 1, 2):
                    page = [normalized_entry(B, level, q0+j, d0+j,
                                             output_u, kind)
                            for j in range(A+1)]
                    jump = [adjacent_increment(B, level, q0+j, d0+j,
                                               output_u, kind)
                            for j in range(A+1)]
                    assert sum(comb(A, j)*page[j]
                               for j in range(A+1)) == 0
                    assert sum(comb(A, j)*jump[j]
                               for j in range(A+1)) == 0
                    checked += 1
                    nonzero_pages += any(page)
                    nonzero_jumps += any(jump)

    assert nonzero_pages and nonzero_jumps

    print("closed coefficient formula agrees with the original factorial-Stirling sum")
    print("exact stable-chamber normalized-page and adjacent-jump packets checked:", checked)
    print("nonzero page/jump packets:", nonzero_pages, nonzero_jumps)
    print("PASS: source exponent A gives alternating polynomial degree <= A-1")
