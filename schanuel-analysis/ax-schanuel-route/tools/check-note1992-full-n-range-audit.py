#!/usr/bin/env python3
"""Exact audits for the full 4 <= n <= 4N d=4 range split."""

from fractions import Fraction
from math import comb, factorial, isqrt, log


def partitions_of(q: int, max_len: int = 4, max_part: int | None = None):
    if max_len == 0:
        if q == 0:
            yield ()
        return
    if max_part is None:
        max_part = q
    for first in range(min(q, max_part), -1, -1):
        for tail in partitions_of(q - first, max_len - 1, first):
            yield (first,) + tail


def hook_product(partition: tuple[int, ...]) -> int:
    ans = 1
    for i, row in enumerate(partition):
        for j in range(row):
            below = sum(other > j for other in partition[i + 1 :])
            ans *= row - j + below
    return ans


def boxes(partition: tuple[int, ...]):
    for i, row in enumerate(partition, start=1):
        for j in range(1, row + 1):
            yield i, j


def absolute_partition_weight(N: int, n: int, partition: tuple[int, ...]) -> Fraction:
    m, C, D = n - 3, 66 * N - n + 4, 118 * N - n
    ans = Fraction(1, hook_product(partition) ** 2)
    for i, j in boxes(partition):
        content = j - i
        ans *= Fraction((-m + content) ** 2 * (D + 4 + content),
                        (D + 3 + content) * (C + content))
    return ans


def xbar(N: int, n: int) -> Fraction:
    A, D = 66 * N - n + 1, 118 * N - n
    return Fraction(n * n, A) * Fraction(D + 1, D)


def check_box_bound() -> None:
    for N in range(1, 8):
        for n in range(4, 4 * N + 1):
            xb = xbar(N, n)
            m = n - 3
            for q in range(0, min(10, 4 * m) + 1):
                for partition in partitions_of(q):
                    if partition[0] <= m:
                        assert absolute_partition_weight(N, n, partition) <= xb**q / hook_product(partition) ** 2


def check_hook_mass() -> None:
    # Robinson--Schensted: sum_(lambda |- q) 1/h_lambda^2=1/q!.
    # For q<=4 all partitions have <=4 rows; thereafter check the unrestricted
    # identity separately while the d=4 sum is necessarily smaller.
    for q in range(11):
        unrestricted = sum(Fraction(1, hook_product(p) ** 2)
                           for p in partitions_of(q, max_len=q or 1))
        assert unrestricted == Fraction(1, factorial(q))
        four_rows = sum(Fraction(1, hook_product(p) ** 2)
                        for p in partitions_of(q, max_len=4))
        assert four_rows <= unrestricted


def check_simple_strict_region() -> None:
    # If n <= (13/2)sqrt(N), then n^2 <= 169N/4.  The target range also
    # gives A>=62N+1 and D>=114N.
    universal = Fraction(169, 248) * Fraction(115, 114)
    assert universal == Fraction(19435, 28272)
    assert universal < Fraction(69, 100)
    # log 2 = 2 sum_{k>=0} 1/((2k+1)3^(2k+1)) > 56/81 > 69/100.
    assert Fraction(56, 81) > Fraction(69, 100)
    assert float(Fraction(56, 81)) < log(2)
    for N in range(1, 151):
        # Largest integer n with 2n <= 13 sqrt(N), tested without floats.
        cap = min(4 * N, isqrt(169 * N // 4))
        while (cap + 1) ** 2 * 4 <= 169 * N:
            cap += 1
        while cap * cap * 4 > 169 * N:
            cap -= 1
        for n in range(4, cap + 1):
            assert xbar(N, n) < Fraction(69, 100)


def coefficient_multiplier(N: int, n: int, r: int) -> Fraction:
    if r > n:
        return Fraction(0)
    A, D = 66 * N - n + 1, 118 * N - n
    ans = Fraction(D + r, D)
    for j in range(r):
        ans *= Fraction((n - j) ** 2 * A, n * n * (A + j))
    return ans


def check_transition_domination() -> None:
    for N in range(1, 21):
        for n in range(4, 4 * N + 1):
            D = 118 * N - n
            for r in range(n + 1):
                value = coefficient_multiplier(N, n, r)
                assert 0 <= value <= Fraction(D + r, D) <= Fraction(59, 57)


def check_general_compact_parameters() -> None:
    # Gamma(A) [u^(A+r-1)] exp(u) = Gamma(A)/Gamma(A+r)=1/(A)_r.
    for N in range(1, 9):
        for n in range(4, 4 * N + 1):
            A, R = 66 * N - n + 1, 66 * N - n
            assert A == R + 1 and R >= 62 * N
            rising = 1
            for r in range(n + 1):
                if r:
                    rising *= A + r - 1
                extracted = Fraction(factorial(A - 1), factorial(A + r - 1))
                assert extracted == Fraction(1, rising)
            # The outer saddle is always inside one Gaussian width times 2/31.
            assert Fraction(n, R) <= Fraction(2, 31)


def main() -> None:
    check_box_bound()
    check_hook_mass()
    check_simple_strict_region()
    check_transition_domination()
    check_general_compact_parameters()
    print("Note 1992 full-n range audit: PASS")


if __name__ == "__main__":
    main()
