#!/usr/bin/env python3
"""Exact error-bound audits for the effective compact-x algorithm."""

from fractions import Fraction
from itertools import permutations
from math import factorial, isqrt


CUTOFF = 60


def ceil_sqrt_fraction(value: Fraction) -> int:
    q = value.numerator // value.denominator
    root = isqrt(q)
    while root * root * value.denominator < value.numerator:
        root += 1
    return root


def power_series_upper(k: int, M: Fraction = Fraction(1)) -> Fraction:
    total = sum((Fraction(r**k, factorial(r) ** 2) * M**r
                 for r in range(CUTOFF + 1)), Fraction(0))
    r = CUTOFF + 1
    first = Fraction(r**k, factorial(r) ** 2) * M**r
    if k:
        ratio = M * Fraction((r + 1) ** k, r**k * (r + 1) ** 2)
    else:
        ratio = M * Fraction(1, (r + 1) ** 2)
    assert 0 <= ratio < 1
    return total + first / (1 - ratio)


def factorial_moment_upper(j: int, M: Fraction = Fraction(1)) -> Fraction:
    """Upper bound for sum r^j r(r-1) M^r/(r!)^2."""
    total = sum((Fraction(r ** (j + 1) * (r - 1), factorial(r) ** 2) * M**r
                 for r in range(CUTOFF + 1)), Fraction(0))
    # On the omitted tail r^(j+1)(r-1) <= r^(j+2).
    r = CUTOFF + 1
    k = j + 2
    first = Fraction(r**k, factorial(r) ** 2) * M**r
    ratio = M * Fraction((r + 1) ** k, r**k * (r + 1) ** 2)
    return total + first / (1 - ratio)


def multiplier(N: int, n: int, r: int) -> Fraction:
    if r > n:
        return Fraction(0)
    A, D = 66 * N - n + 1, 118 * N - n
    ans = Fraction(D + r, D)
    for ell in range(r):
        ans *= Fraction((n - ell) ** 2 * A, n * n * (A + ell))
    return ans


def check_pointwise_error() -> None:
    for N in range(1, 15):
        for n in range(4, 4 * N + 1):
            A, D = 66 * N - n + 1, 118 * N - n
            beta = Fraction(1, n) + Fraction(1, 2 * A)
            for r in range(n + 1):
                R = multiplier(N, n, r)
                bound = Fraction(r, D) + beta * r * (r - 1)
                assert abs(R - 1) <= bound


def error_vector(N: int, delta: Fraction, M: Fraction) -> tuple[list[Fraction], list[Fraction], int]:
    nu = max(4, ceil_sqrt_fraction(delta * (62 * N + 1)))
    S = [power_series_upper(k, M) for k in range(7)]
    E = []
    for j in range(7):
        error = power_series_upper(j + 1, M) / (114 * N)
        error += (Fraction(1, nu) + Fraction(1, 2 * (62 * N + 1))) * factorial_moment_upper(j, M)
        # For the explicit [2/3,1] certificate below, nu is so large that
        # the omitted Bessel tail is < N^-2.  General bands retain the tail
        # U_j(nu;M) explicitly, as stated in Note 1995.
        assert nu - 1 >= 2 * N.bit_length()
        error += Fraction(1, N * N)
        E.append(error)
    return S, E, nu


def determinant_error(S: list[Fraction], E: list[Fraction]) -> Fraction:
    answer = Fraction(0)
    for p in permutations(range(4)):
        enlarged = Fraction(1)
        base = Fraction(1)
        for i in range(4):
            k = i + p[i]
            enlarged *= S[k] + E[k]
            base *= S[k]
        answer += enlarged - base
    return answer


def check_certified_example() -> None:
    # On x in [2/3,1], -G=sqrt(x)J_1(2sqrt(x)) >= x-x^2/2 >=4/9.
    # Hence H_Bes >= (2/3)^2(4/9)^4=1024/59049.
    lower = Fraction(1024, 59049)
    N = 3_000_000_000_000
    S, E, nu = error_vector(N, Fraction(2, 3), Fraction(1))
    assert nu == 11_135_529
    assert determinant_error(S, E) < lower


def check_small_tail_low_N() -> None:
    def xbar(N: int, n: int) -> Fraction:
        A, D = 66 * N - n + 1, 118 * N - n
        return Fraction(n * n, A) * Fraction(D + 1, D)

    # xbar is increasing in n.  The endpoint settles the entire triangles
    # N=1,2, but not N=3.
    assert xbar(1, 4) < Fraction(69, 100)
    assert xbar(2, 8) < Fraction(69, 100)
    assert xbar(3, 12) > Fraction(69, 100)
    for N in (1, 2):
        assert all(xbar(N, n) < Fraction(69, 100)
                   for n in range(4, 4 * N + 1))


def main() -> None:
    check_pointwise_error()
    check_certified_example()
    check_small_tail_low_N()
    print("Note 1995 effective compact-band audit: PASS")


if __name__ == "__main__":
    main()
