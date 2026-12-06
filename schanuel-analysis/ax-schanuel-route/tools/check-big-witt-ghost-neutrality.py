#!/usr/bin/env python3
"""Exact checks for Note 1488: the big-Witt ghost determinant ledger."""

from math import factorial, gcd
from functools import reduce

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def vp(n: int, p: int) -> int:
    out = 0
    while n % p == 0 and n:
        n //= p
        out += 1
    return out


def primes_upto(n: int):
    return list(sp.primerange(2, n + 1))


def lcm(values):
    return reduce(lambda a, b: a * b // gcd(a, b), values, 1)


def symbolic_check(N: int):
    aa = sp.symbols(f"a1:{N + 1}")
    ghosts = []
    for m in range(1, N + 1):
        ghosts.append(sum(d * aa[d - 1] ** (m // d) for d in divisors(m)))
    jac = sp.Matrix(ghosts).jacobian(aa)

    for m in range(1, N + 1):
        for n in range(1, N + 1):
            expected = m * aa[n - 1] ** (m // n - 1) if m % n == 0 else 0
            assert sp.expand(jac[m - 1, n - 1] - expected) == 0
    assert sp.factor(jac.det()) == factorial(N)

    # Every principal filtered submatrix stays triangular with diagonal S.
    for S in ({1, N}, set(range(1, N + 1, 2)), set(range(2, N + 1, 2))):
        if not S:
            continue
        idx = [s - 1 for s in sorted(S)]
        minor = jac.extract(idx, idx)
        assert sp.factor(minor.det()) == sp.prod(sorted(S))


def origin_smith_check(N: int):
    diag = sp.diag(*range(1, N + 1))
    snf = smith_normal_form(diag, domain=ZZ)
    invariants = [abs(int(snf[i, i])) for i in range(N)]
    assert all(invariants[i + 1] % invariants[i] == 0 for i in range(N - 1))
    assert sp.prod(invariants) == factorial(N)
    for p in primes_upto(N):
        smith_v = sum(vp(x, p) for x in invariants)
        legendre_v = sum(N // (p**r) for r in range(1, 1 + int(sp.log(N, p))) if p**r <= N)
        assert smith_v == legendre_v == vp(factorial(N), p)


def normalized_denominator_check(N: int):
    aa = sp.symbols(f"a1:{N + 1}")
    row_denominators = []
    for m in range(1, N + 1):
        normalized = sum(sp.Rational(d, m) * aa[d - 1] ** (m // d) for d in divisors(m))
        denoms = [int(c.q) for c in sp.Poly(normalized, *aa).coeffs()]
        row_den = lcm(denoms)
        assert row_den == m  # coefficient of a_1^m is exactly 1/m
        row_denominators.append(row_den)
    assert sp.prod(row_denominators) == factorial(N)


def main():
    for N in range(1, 9):
        symbolic_check(N)
    for N in range(1, 31):
        origin_smith_check(N)
        normalized_denominator_check(N)
    print("PASS: big-Witt ghost map has factorial index and exact determinant neutrality")


if __name__ == "__main__":
    main()

