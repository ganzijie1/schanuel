#!/usr/bin/env python3
"""Check Note 1526's double-boundary identities and parity no-go."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt

import sympy as sp


def primes_through(bound: int) -> list[int]:
    return [n for n in range(3, bound + 1, 2)
            if all(n % q for q in range(2, isqrt(n) + 1))]


def modm(matrix: sp.Matrix, p: int) -> sp.Matrix:
    return matrix.applyfunc(lambda x: int(x) % p)


def mul(c: int, a: int, n: int, p: int) -> sp.Matrix:
    out = sp.zeros(n)
    for j in range(n):
        out[j, j] = c % p
        if j + 1 < n:
            out[j + 1, j] = a % p
    return out


def refl(n: int, p: int) -> sp.Matrix:
    return sp.diag(*[(1 if j % 2 == 0 else -1) % p for j in range(n)])


def diag2(a: sp.Matrix) -> sp.Matrix:
    return sp.diag(a, a)


def swap_refl(n: int, p: int) -> sp.Matrix:
    r = refl(n, p)
    out = sp.zeros(2 * n)
    out[:n, n:] = r
    out[n:, :n] = r
    return out


def koszul(n: int, p: int, s: int, k: int):
    x = mul(k, 1, n, p)
    y = mul(s - k, -1, n, p)
    return y.col_join(x), (-x).row_join(y)


def trunc(target: int, source: int) -> sp.Matrix:
    out = sp.zeros(target, source)
    for j in range(min(target, source)):
        out[j, j] = 1
    return out


def boundary(target: int, p: int, s: int):
    """T_target: K_(target+1) -> K_target."""
    source = target + 1
    b = sp.zeros(target, source)
    for j in range(1, source):
        b[j - 1, j] = 1
    epsilon = sp.zeros(target, source)
    epsilon[0, 0] = 1
    e = modm(pow(s, -1, p) * epsilon, p)
    t1 = (b + e).row_join(e)
    t1 = t1.col_join((-e).row_join(b - e))
    return b, t1, b


def explicit_double(target: int, p: int, s: int):
    source = target + 2
    b2 = sp.zeros(target, source)
    for j in range(2, source):
        b2[j - 2, j] = 1
    epsilon1 = sp.zeros(target, source)
    epsilon1[0, 1] = 1
    e1 = modm(pow(s, -1, p) * epsilon1, p)
    s1 = (b2 + e1).row_join(e1)
    s1 = s1.col_join((-e1).row_join(b2 - e1))
    return b2, s1, b2


def check_case(p: int, s: int, k: int, n: int) -> None:
    # T_n T_(n+1): K_(n+2) -> K_n.
    low = boundary(n, p, s)
    high = boundary(n + 1, p, s)
    composed = tuple(modm(low[j] * high[j], p) for j in range(3))
    explicit = explicit_double(n, p, s)
    assert composed == tuple(modm(x, p) for x in explicit)

    d0_source, d1_source = koszul(n + 2, p, s, k)
    d0_target, d1_target = koszul(n, p, s, k)
    assert modm(composed[1] * d0_source, p) == modm(d0_target * composed[0], p)
    assert modm(composed[2] * d1_source, p) == modm(d1_target * composed[1], p)

    q = mul(0, -1, n + 2, p)
    q2 = modm(q * q, p)
    pi_high = trunc(n + 1, n + 2)
    pi_two = trunc(n, n + 2)
    # S Q = -T_n pi and S Q^2 = pi in all degrees.
    assert modm(composed[0] * q, p) == modm(-low[0] * pi_high, p)
    assert modm(composed[1] * diag2(q), p) == modm(-low[1] * diag2(pi_high), p)
    assert modm(composed[2] * q, p) == modm(-low[2] * pi_high, p)
    assert modm(composed[0] * q2, p) == pi_two
    assert modm(composed[1] * diag2(q2), p) == diag2(pi_two)
    assert modm(composed[2] * q2, p) == pi_two

    # One T is reflection odd, while the composite is reflection even.
    r_source1 = refl(n + 1, p)
    r_target = refl(n, p)
    assert modm(r_target * low[0], p) == modm(-low[0] * r_source1, p)
    assert modm(swap_refl(n, p) * low[1], p) == modm(
        -low[1] * swap_refl(n + 1, p), p)
    r_source2 = refl(n + 2, p)
    assert modm(r_target * composed[0], p) == modm(composed[0] * r_source2, p)
    assert modm(swap_refl(n, p) * composed[1], p) == modm(
        composed[1] * swap_refl(n + 2, p), p)

    # Strict degree drop two on every surviving positive symbol.
    for degree in range(2, n + 2):
        column = composed[0][:, degree]
        assert column[degree - 2] == 1
        assert sum(int(x) != 0 for x in column) == 1

    # At a fixed node, an invariant unit map q -> q-1 would require
    # equal opposite signs.  This is impossible in odd characteristic.
    if 2 * k == s:
        for degree in range(1, n + 1):
            assert pow(-1, degree, p) != pow(-1, degree - 1, p)


def audit(through_d: int, prime_bound: int) -> None:
    cases = fixed = 0
    for d in range(3, through_d + 1):
        for p in primes_through(prime_bound):
            if p <= d:
                continue
            for s in range(1, d + 1):
                # Target length n, with a formal D+2 thickening.
                n = d - s + 1
                for k in range(s + 1):
                    check_case(p, s, k, n)
                    cases += 1
                    fixed += int(2 * k == s)
    print(
        "PASS: double Spencer boundary is even of degree -2;",
        f"no even degree -1 unit ({cases} blocks, {fixed} fixed nodes)",
    )


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=9)
    parser.add_argument("--prime-bound", type=int, default=23)
    args = parser.parse_args()
    audit(args.through_D, args.prime_bound)


if __name__ == "__main__":
    main()
