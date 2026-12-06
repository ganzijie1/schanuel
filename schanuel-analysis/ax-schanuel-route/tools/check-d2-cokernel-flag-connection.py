#!/usr/bin/env python3
"""Exact arm/cokernel flags and Hermite-excess connection coefficients."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp
from sympy.functions.combinatorial.numbers import stirling


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mixed_signatures", HERE / "check-d2-mixed-popov-signatures.py")
assert SPEC is not None and SPEC.loader is not None
MIXED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MIXED)
COEFFICIENTS = MIXED.COEFFICIENTS


def right_flags(s: int):
    answer = []
    for q in range(1, s + 1):
        n = 2 * q + 1
        v = s - q
        for r in range(1, q + 1):
            answer.extend(((q, r, "+", n - r, r, v),
                           (q, r, "-", n - r - 1, r, v)))
    return answer


def left_flags(s: int):
    return [(q, r, epsilon, 2 * q + 1 + 2 * r - 1 + epsilon)
            for q in range(1, s + 1)
            for r in range(1, q + 1)
            for epsilon in (0, 1)]


def local_flag_matrix(q: int) -> sp.Matrix:
    n = 2 * q + 1
    blocks = []
    for r in range(1, q + 1):
        blocks.append(sp.Matrix([[r - n, r - n + 1], [1, 1]]))
    return sp.diag(*blocks)


def negative_binomial(a: int, k: int) -> int:
    if k < 0:
        return 0
    if a == 0:
        return 1 if k == 0 else 0
    return (-1) ** k * comb(a + k - 1, k)


def excess_entry(kind, d: int, excess: int) -> Fraction:
    """Contribution of Hermite ell=v+excess to deficit d."""
    a, r, v = kind
    ell = v + excess
    if v == 0:
        hermite = Fraction(1) if ell == 0 else Fraction(0)
    else:
        hermite = Fraction(
            factorial(v) * int(stirling(ell, v, kind=2)), factorial(ell))
    if not hermite:
        return Fraction(0)
    answer = Fraction(0)
    for i in range(r + 1):
        k = d - (a + r + i + 2 * ell)
        answer += (comb(r, i) * 2 ** (r - i)
                   * negative_binomial(a, k) * hermite)
    return answer


def exact_entry_by_excess(kind, d: int, radial_degree: int) -> Fraction:
    a, _r, v = kind
    answer = Fraction(0)
    # q-u = d-a-v-excess, so excess is forced by the radial degree.
    excess = d - a - v - radial_degree
    if excess >= 0:
        answer = excess_entry(kind, d, excess)
    return answer


def audit_connections(s: int) -> None:
    N = s * (s + 1)
    left = left_flags(s)
    right = right_flags(s)
    assert len(left) == len(right) == N

    pairing = sp.diag(*[local_flag_matrix(q) for q in range(1, s + 1)])
    assert pairing.shape == (N, N)
    assert pairing.rank() == N
    assert pairing.det() == (-1) ** (s * (s + 1) // 2)

    # Audit the closed Stirling/binomial excess formula against the exact
    # coefficient routine on every active chart type in a finite window.
    for kind in MIXED.active_chart(s):
        for d in range(2, 2 * (s + 1) ** 2):
            for radial_degree in range(0, 2 * s + 4):
                expected = COEFFICIENTS.coefficient(
                    kind, d, radial_degree)
                actual = exact_entry_by_excess(kind, d, radial_degree)
                assert actual == expected, (
                    s, kind, d, radial_degree, actual, expected)

    _B, _chart, labels, _rows, matrix = MIXED.exact_matrix(s)
    full = len(labels) - matrix.rank()
    pure = sum(
        len(indices) - MIXED.subrank(matrix, indices)
        for v in range(s + 1)
        for indices in [[i for i, label in enumerate(labels)
                         if label[3] == v]]
    )
    mixed = full - pure
    assert mixed == N * N
    print({
        "s": s,
        "left_flag_size": N,
        "right_flag_size": N,
        "local_pairing_rank": pairing.rank(),
        "local_pairing_det": pairing.det(),
        "four_index_board": N * N,
        "exact_mixed_quotient": mixed,
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for page in args.pages:
        audit_connections(page)
    print("PASS over Q: cokernel flags and Stirling/binomial connections")
