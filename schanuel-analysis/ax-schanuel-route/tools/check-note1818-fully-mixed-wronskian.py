#!/usr/bin/env python3
"""Exact audits for the fully mixed Wronskians in Note 1818."""

import argparse
from functools import lru_cache
from itertools import product
from math import comb, factorial
from random import Random

from flint import fmpz_mat, nmod_mat
import sympy as sp


@lru_cache(None)
def stirling1(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    return stirling1(n - 1, k - 1) - (n - 1) * stirling1(n - 1, k)


def original_entry(r: int, column: tuple[int, int, int], alpha: int = 1, gamma: int = 1) -> int:
    """D^r z^k exp(a*alpha*z) log(1+gamma*z)^j at zero."""
    a, j, k = column
    if r < k:
        return 0
    m = r - k
    core = factorial(j) * sum(
        comb(m, n) * stirling1(n, j) * gamma**n * (a * alpha) ** (m - n)
        for n in range(j, m + 1)
    )
    return factorial(r) // factorial(m) * core


def transformed_entry(r: int, column: tuple[int, int, int]) -> int:
    """D^r z^k (exp(z)-1)^a log(1+z)^j at zero."""
    a, j, k = column
    return sum((-1) ** (a - i) * comb(a, i) * original_entry(r, (i, j, k)) for i in range(a + 1))


def matrix(columns: list[tuple[int, int, int]], transformed: bool = False, alpha: int = 1) -> fmpz_mat:
    entry = transformed_entry if transformed else lambda r, c: original_entry(r, c, alpha=alpha)
    return fmpz_mat([[entry(r, column) for column in columns] for r in range(len(columns))])


def full_simplex(L: int) -> list[tuple[int, int, int]]:
    return [
        (a, j, k)
        for a in range(L + 1)
        for j in range(L + 1 - a)
        for k in range(L + 1 - a - j)
    ]


def bareiss_det(rows: list[list[int]]) -> tuple[int, int]:
    """Fraction-free determinant with exact row-pivot sign accounting."""
    A = [row[:] for row in rows]
    n = len(A)
    if n == 1:
        return A[0][0], 0
    previous = 1
    swaps = 0
    for q in range(n - 1):
        pivot = next((r for r in range(q, n) if A[r][q]), None)
        if pivot is None:
            return 0, swaps
        if pivot != q:
            A[q], A[pivot] = A[pivot], A[q]
            swaps += 1
        for r in range(q + 1, n):
            for c in range(q + 1, n):
                numerator = A[q][q] * A[r][c] - A[r][q] * A[q][c]
                assert numerator % previous == 0
                A[r][c] = numerator // previous
        previous = A[q][q]
        for r in range(q + 1, n):
            A[r][q] = 0
    return (-1) ** swaps * A[-1][-1], swaps


def addable_points(shape: frozenset[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    limit = len(shape)
    answer = []
    for a in range(limit + 1):
        for j in range(limit + 1 - a):
            for k in range(limit + 1 - a - j):
                point = (a, j, k)
                if point in shape:
                    continue
                if a and (a - 1, j, k) not in shape:
                    continue
                if j and (a, j - 1, k) not in shape:
                    continue
                if k and (a, j, k - 1) not in shape:
                    continue
                answer.append(point)
    return answer


def exhaustive_lower_sets(max_size: int = 12) -> list[int]:
    level = {frozenset({(0, 0, 0)})}
    counts = []
    for size in range(1, max_size + 1):
        counts.append(len(level))
        for shape in level:
            columns = sorted(shape)
            assert matrix(columns).det() != 0
        following = set()
        for shape in level:
            for point in addable_points(shape):
                following.add(shape | {point})
        level = following
    return counts


def random_lower_set(size: int, rng: Random) -> list[tuple[int, int, int]]:
    shape = frozenset({(0, 0, 0)})
    while len(shape) < size:
        boundary = set()
        for a, j, k in shape:
            for point in ((a + 1, j, k), (a, j + 1, k), (a, j, k + 1)):
                x, y, z = point
                if point in shape:
                    continue
                if x and (x - 1, y, z) not in shape:
                    continue
                if y and (x, y - 1, z) not in shape:
                    continue
                if z and (x, y, z - 1) not in shape:
                    continue
                boundary.add(point)
        shape = shape | {rng.choice(tuple(boundary))}
    return sorted(shape)


def parameter_polynomial(t: int) -> int:
    coefficients = [
        -1_036_800, -3_214_080, -3_628_800, -920_160, 988_416,
        1_458_432, 1_584_720, 1_256_940, 675_216, 253_800,
        67_668, 12_495, 1_530, 114, 4,
    ]
    return sum(coefficient * t**degree for degree, coefficient in enumerate(coefficients))


def unsigned_stirling1(n: int, k: int) -> int:
    n, k = int(n), int(k)
    return int((-1) ** (n - k) * stirling1(n, k))


def audit_mixed_axes() -> None:
    """Exact inverse-Riordan minor identity for the provable mixed subfamily."""
    for A in range(1, 6):
        for J in range(1, 6):
            N = A + J + 1
            Q = sp.Matrix(N, N, lambda n, k: sp.Rational(
                factorial(k) * unsigned_stirling1(n, k), factorial(n)
            ))
            Q2 = Q * Q
            rows = list(range(A + 1, A + J + 1))
            columns = list(range(1, J + 1))
            inverse_riordan_minor = sp.factor(Q2.extract(rows, columns).det())
            assert inverse_riordan_minor > 0

            solid = sp.factor(Q.extract(rows, columns).det())
            solid_formula = sp.Rational(
                factorial(A) ** J * sp.prod(factorial(c) for c in columns),
                sp.prod(factorial(r) for r in rows),
            )
            assert solid == solid_formula > 0

            # Canonical lexicographic order: 1,X,...,X^J,Y,...,Y^A.
            axes = [(0, j, 0) for j in range(J + 1)] + [(a, 0, 0) for a in range(1, A + 1)]
            wronskian = int(matrix(axes).det())
            row_factorials = sp.prod(factorial(r) for r in range(N))
            assert wronskian == row_factorials * inverse_riordan_minor
            assert wronskian > 0

    # Stronger three-axis family 1,z,...,z^K,X,...,X^J,Y,...,Y^A.
    for A in range(1, 5):
        for J in range(1, 5):
            for K in range(1, 5):
                N = A + J + K + 1
                Q = sp.Matrix(N, N, lambda n, k: sp.Rational(
                    factorial(k) * unsigned_stirling1(n, k), factorial(n)
                ))
                Q2 = Q * Q
                rows = list(range(A + 1, N))
                block = Q.extract(rows, list(range(1, K + 1))).row_join(
                    Q2.extract(rows, list(range(1, J + 1)))
                )
                positive_minor = sp.factor(block.det())
                assert positive_minor > 0

                axes = (
                    [(0, 0, k) for k in range(K + 1)]
                    + [(0, j, 0) for j in range(1, J + 1)]
                    + [(a, 0, 0) for a in range(1, A + 1)]
                )
                wronskian = int(matrix(axes).det())
                row_factorials = sp.prod(factorial(r) for r in range(N))
                assert wronskian == (-1) ** (K * J) * row_factorials * positive_minor
                assert (wronskian > 0) == (K * J % 2 == 0)


def audit_parameter_identity() -> None:
    columns = full_simplex(2)
    # Degree <= sum(0..9)-sum(k+j)=35.  Agreement at 36 distinct integers
    # therefore certifies the polynomial identity over Q.
    assert sum(range(10)) - sum(k + j for a, j, k in columns) == 35
    for t in range(36):
        determinant = int(matrix(columns, alpha=t).det())
        assert determinant == -256 * t**13 * parameter_polynomial(t)
    assert parameter_polynomial(1) < 0
    # Clear the denominator of P(11/10); only its positive sign is needed.
    assert sum(
        coefficient * 11**degree * 10 ** (14 - degree)
        for degree, coefficient in enumerate([
            -1_036_800, -3_214_080, -3_628_800, -920_160, 988_416,
            1_458_432, 1_584_720, 1_256_940, 675_216, 253_800,
            67_668, 12_495, 1_530, 114, 4,
        ])
    ) > 0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--extended",
        action="store_true",
        help="reproduce the size-16 exhaustive and 250-per-size random scans",
    )
    args = parser.parse_args()
    audit_mixed_axes()
    exact = {
        0: (1, 1, 1),
        1: (4, -1, 2),
        2: (10, 1, 30),
        3: (20, -1, 224),
        4: (35, -1, 961),
    }
    for L, (wanted_n, wanted_sign, wanted_bits) in exact.items():
        columns = full_simplex(L)
        ordinary = matrix(columns)
        transformed = matrix(columns, transformed=True)
        determinant = int(ordinary.det())
        assert ordinary == transformed or ordinary.det() == transformed.det()
        assert len(columns) == wanted_n
        assert (1 if determinant > 0 else -1) == wanted_sign
        assert abs(determinant).bit_length() == wanted_bits
        if L <= 2:
            rows = [[int(ordinary[r, c]) for c in range(wanted_n)] for r in range(wanted_n)]
            bareiss, _ = bareiss_det(rows)
            assert bareiss == determinant

    # Higher full simplices: two independent modular nonvanishing witnesses.
    expected_residues = {
        5: (443_440_470, 758_893_740),
        6: (434_871_531, 502_507_906),
        7: (83_909_967, 216_235_554),
        8: (37_832_763, 689_344_369),
    }
    primes = (1_000_000_007, 1_000_000_009)
    for L, wanted in expected_residues.items():
        columns = full_simplex(L)
        rows = [[original_entry(r, column) for column in columns] for r in range(len(columns))]
        got = tuple(int(nmod_mat(rows, prime).det()) for prime in primes)
        assert got == wanted and all(got)

    max_size = 16 if args.extended else 12
    counts = exhaustive_lower_sets(max_size)
    expected_counts = [
        1, 3, 6, 13, 24, 48, 86, 160, 282, 500, 859, 1479,
        2485, 4167, 6879, 11297,
    ]
    assert counts == expected_counts[:max_size]

    rng = Random(1818)
    primes = (1_000_000_007, 1_000_000_009)
    random_trials = 250 if args.extended else 50
    for size in (20, 30, 40, 50):
        for _ in range(random_trials):
            columns = random_lower_set(size, rng)
            rows = [[original_entry(r, column) for column in columns] for r in range(size)]
            residues = [int(nmod_mat(rows, prime).det()) for prime in primes]
            assert any(residues)

    audit_parameter_identity()
    print("Note 1818 fully mixed Wronskian audit: PASS")
    print(f"all componentwise lower sets of sizes <= {max_size}: exact nonzero")
    print(f"random lower sets at sizes 20,30,40,50: {random_trials} per size, two-prime audit")
    print("full simplices L <= 4: exact nonzero; L=5..8: two-prime nonzero witnesses")
    print("parameter ratio counterexample bracket: 1 < alpha/gamma < 11/10")
    print("Warning: all-order nonvanishing at alpha=gamma=1 remains a conjecture.")


if __name__ == "__main__":
    main()
