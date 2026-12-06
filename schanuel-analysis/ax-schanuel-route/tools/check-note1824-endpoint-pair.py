#!/usr/bin/env python3
"""Exact and modular audits for Note 1824's endpoint pair."""

import argparse
from functools import lru_cache
from math import comb, factorial
from random import Random

from flint import fmpz_mat, nmod_mat
import sympy as sp


PRIMES = (1_000_000_007, 1_000_000_009)


@lru_cache(None)
def unsigned_stirling1(n: int, j: int) -> int:
    if n == j == 0:
        return 1
    if n == 0 or j < 0 or j > n:
        return 0
    return unsigned_stirling1(n - 1, j - 1) + (n - 1) * unsigned_stirling1(n - 1, j)


@lru_cache(None)
def endpoint_entry(r: int, column: tuple[int, int]) -> int:
    """D^r ((exp(2t)-1)^a (-log(1-t))^j) at t=0."""
    a, j = column
    return sum(
        (-1) ** (a - i)
        * comb(a, i)
        * sum(
            comb(r, n) * (2 * i) ** (r - n) * factorial(j) * unsigned_stirling1(n, j)
            for n in range(j, r + 1)
        )
        for i in range(a + 1)
    )


def integer_matrix(columns: list[tuple[int, int]]) -> list[list[int]]:
    return [[endpoint_entry(r, column) for column in columns] for r in range(len(columns))]


def rectangle(d: int) -> list[tuple[int, int]]:
    return [(a, j) for a in range(d + 1) for j in range(d + 1)]


def residues(columns: list[tuple[int, int]]) -> tuple[int, int]:
    rows = integer_matrix(columns)
    return tuple(int(nmod_mat(rows, prime).det()) for prime in PRIMES)


def addable(shape: frozenset[tuple[int, int]]) -> list[tuple[int, int]]:
    answer = []
    limit = len(shape)
    for a in range(limit + 1):
        for j in range(limit + 1 - a):
            point = (a, j)
            if point in shape:
                continue
            if a and (a - 1, j) not in shape:
                continue
            if j and (a, j - 1) not in shape:
                continue
            answer.append(point)
    return answer


def exhaustive_lower_sets(max_size: int) -> list[int]:
    level = {frozenset({(0, 0)})}
    counts = []
    for _size in range(1, max_size + 1):
        counts.append(len(level))
        for shape in level:
            assert fmpz_mat(integer_matrix(sorted(shape))).det() != 0
        following = set()
        for shape in level:
            for point in addable(shape):
                following.add(shape | {point})
        level = following
    return counts


def random_lower_set(size: int, rng: Random) -> list[tuple[int, int]]:
    shape = frozenset({(0, 0)})
    while len(shape) < size:
        shape = shape | {rng.choice(addable(shape))}
    return sorted(shape)


def audit_rectangles(max_d: int) -> None:
    expected = {
        0: (1, 1),
        1: (20, 20),
        2: (971_023_762, 971_032_654),
        3: (57_663_965, 381_637_916),
        4: (795_975_762, 340_681_623),
        5: (18_401_461, 896_875_549),
        6: (956_868_862, 423_827_723),
        7: (17_872_000, 677_717_786),
        8: (371_416_117, 357_309_197),
        9: (307_240_452, 803_980_510),
        10: (776_606_799, 766_871_637),
        11: (997_181_311, 79_016_427),
        12: (119_526_533, 922_556_976),
    }
    exact_sign_bits = {
        0: (1, 1),
        1: (1, 5),
        2: (-1, 43),
        3: (1, 196),
        4: (-1, 600),
    }
    exact_values = {0: 1, 1: 20, 2: -4_445_029_007_360}
    for d in range(max_d + 1):
        columns = rectangle(d)
        got = residues(columns)
        assert got == expected[d]
        assert all(got)
        if d <= 4:
            determinant = int(fmpz_mat(integer_matrix(columns)).det())
            sign = 1 if determinant > 0 else -1 if determinant < 0 else 0
            assert (sign, abs(determinant).bit_length()) == exact_sign_bits[d]
            if d in exact_values:
                assert determinant == exact_values[d]


def audit_axis_counterexample() -> None:
    # Canonical columns 1,t,V,U and derivative rows 0,1,2,3.
    M = sp.Matrix([
        [1, 0, 0, 0],
        [0, 1, 1, 2],
        [0, 0, 1, 4],
        [0, 0, 2, 8],
    ])
    assert M.det() == 0
    assert M * sp.Matrix([0, 2, -4, 1]) == sp.zeros(4, 1)

    lam = sp.symbols("lambda")
    M_lam = sp.Matrix([
        [1, 0, 0, 0],
        [0, 1, 1, lam],
        [0, 0, 1, lam**2],
        [0, 0, 2, lam**3],
    ])
    assert sp.factor(M_lam.det()) == lam**2 * (lam - 2)

    # The relevant coefficient minor is the derivative determinant divided
    # by the positive row-factorial product 0!1!2!3! = 12.
    coefficient_minor = sp.Matrix([
        [sp.Rational(1, 2), lam**2 / 2],
        [sp.Rational(1, 3), lam**3 / 6],
    ]).det()
    assert sp.factor(coefficient_minor) == lam**2 * (lam - 2) / 12


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()

    audit_axis_counterexample()
    audit_rectangles(12 if args.extended else 8)

    max_size = 30 if args.extended else 16
    counts = exhaustive_lower_sets(max_size)
    # Two-dimensional lower sets are integer partitions.
    assert counts[:10] == [1, 2, 3, 5, 7, 11, 15, 22, 30, 42]
    if args.extended:
        assert counts[-1] == 5604

    rng = Random(1824)
    samples = 200 if args.extended else 10
    sizes = (40, 60, 80, 100) if args.extended else (40,)
    for size in sizes:
        for _ in range(samples):
            columns = random_lower_set(size, rng)
            got = residues(columns)
            assert got[0] or got[1]

    print(
        "PASS: endpoint rectangles and Ferrers shapes are nonzero in the certified range; "
        "the minimal three-axis simplex is exactly singular"
    )


if __name__ == "__main__":
    main()
