#!/usr/bin/env python3
"""Exact audits for Note 1828's endpoint jet lattice.

The default run stays small.  ``--extended`` adds the d=7 affine
threshold, whose exact Smith computations are noticeably more expensive.
"""

import argparse
from functools import lru_cache
from math import comb, factorial

from flint import fmpz_mat


@lru_cache(None)
def stirling1_unsigned(n: int, j: int) -> int:
    if n == j == 0:
        return 1
    if n == 0 or j < 0 or j > n:
        return 0
    return (
        stirling1_unsigned(n - 1, j - 1)
        + (n - 1) * stirling1_unsigned(n - 1, j)
    )


@lru_cache(None)
def endpoint_entry(n: int, a: int, j: int) -> int:
    """D^n ((exp(2t)-1)^a (-log(1-t))^j) at zero."""
    return sum(
        (-1) ** (a - k)
        * comb(a, k)
        * sum(
            comb(n, ell)
            * (2 * k) ** (n - ell)
            * factorial(j)
            * stirling1_unsigned(ell, j)
            for ell in range(j, n + 1)
        )
        for k in range(a + 1)
    )


def target_q(length: int) -> list[int]:
    """Jets of q=1/(2-exp(2t))=1/(1-U)."""
    q = [1]
    for n in range(1, length):
        q.append(
            sum(comb(n, k) * 2**k * q[n - k] for k in range(1, n + 1))
        )
    return q


def rectangle_rows(d: int, length: int) -> list[list[int]]:
    columns = [(a, j) for a in range(d + 1) for j in range(d + 1)]
    return [
        [endpoint_entry(n, a, j) for a, j in columns]
        for n in range(length)
    ]


def smith_diagonal(rows: list[list[int]]) -> list[int]:
    smith = fmpz_mat(rows).snf()
    return [abs(int(smith[i, i])) for i in range(len(rows))]


def determinant_divisor(rows: list[list[int]]) -> int:
    answer = 1
    for entry in smith_diagonal(rows):
        answer *= entry
    return answer


def affine_order(rows: list[list[int]], q: list[int]) -> int:
    length = len(rows)
    base = determinant_divisor(rows)
    augmented = determinant_divisor(
        [rows[n] + [q[n]] for n in range(length)]
    )
    assert base % augmented == 0
    return base // augmented


def audit_stirling_formula() -> None:
    # Direct low jets: 1, V, U.
    assert rectangle_rows(1, 3) == [
        [1, 0, 0, 0],
        [0, 1, 2, 0],
        [0, 1, 4, 4],
    ]

    # Every column has D^2 f congruent to D f modulo 2.
    for a in range(9):
        for j in range(9):
            assert (endpoint_entry(2, a, j) - endpoint_entry(1, a, j)) % 2 == 0


def audit_bare_smith() -> None:
    expected = {
        1: [1, 1, 2, 10],
        2: [1, 1, 2, 2, 2, 4, 16, 64],
        3: [1, 1, 2, 2, 2, 2, 4, 4, 64, 192],
        4: [1, 1, 2, 2, 2, 2, 4, 4, 8, 48],
        5: [1, 1, 2, 2, 2, 2, 4, 4, 8, 24],
        6: [1, 1, 2, 2, 2, 2, 4, 4, 8, 24],
    }
    for d, wanted in expected.items():
        length = min(len(wanted), (d + 1) ** 2)
        assert smith_diagonal(rectangle_rows(d, length)) == wanted[:length]


def audit_explicit_linear_lift(max_d: int) -> None:
    # q - sum_{a=0}^d U^a = U^(d+1) q has order d+1.
    for d in range(max_d + 1):
        q = target_q(d + 1)
        for n in range(d + 1):
            geometric_jet = sum(endpoint_entry(n, a, 0) for a in range(d + 1))
            assert geometric_jet == q[n]


def audit_affine_thresholds(extended: bool) -> None:
    # c(d,T)=1 until the first listed T; the next value is exact.
    first = {
        1: None,
        2: 9,
        3: 16,
        4: 21,
        5: 28,
        6: 37,
    }
    if extended:
        first[7] = 46

    first_values = {2: 423911, 3: 195160300966438410006737928984812683}
    for d, threshold in first.items():
        size = (d + 1) ** 2
        q = target_q(size)
        rows = rectangle_rows(d, size)
        if threshold is None:
            assert affine_order(rows, q) == 1
            continue
        assert affine_order(rows[: threshold - 1], q) == 1
        value = affine_order(rows[:threshold], q)
        assert value > 1
        if d in first_values:
            assert value == first_values[d]
        else:
            assert value == 3


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()

    audit_stirling_formula()
    audit_bare_smith()
    audit_explicit_linear_lift(20)
    audit_affine_thresholds(args.extended)
    print(
        "PASS: Stirling entries, the universal parity obstruction, the explicit "
        "linear affine lift, and the certified first nonunit thresholds agree"
    )


if __name__ == "__main__":
    main()
