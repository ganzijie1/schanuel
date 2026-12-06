#!/usr/bin/env python3
"""Exact finite audits for Note 1893's compact pi lift."""

from fractions import Fraction
from math import comb, factorial, gcd, lcm


def rq_recurrence(q: int) -> Fraction:
    R = Fraction(0)
    for m in range(q):
        R += Fraction(2 ** (m + 1) * factorial(m) ** 2,
                      factorial(2 * m + 1))
    return -R


def rq_quotient(q: int) -> Fraction:
    total = Fraction(0)
    for k in range(q):
        c = (-1) ** (k + 1) * sum(comb(q, j) for j in range(k + 1, q + 1))
        total += Fraction(c, 2 * k + 1)
    return Fraction(4, 2**q) * total


def odd_lcm(q: int) -> int:
    out = 1
    for k in range(1, 2 * q, 2):
        out = lcm(out, k)
    return out


def ell_coeffs(i: int):
    return [(-1) ** a * factorial(i) * comb(i, a) // factorial(a)
            for a in range(i + 1)]


def exp_tail_integer(m: int) -> int:
    return sum(factorial(m) // factorial(a) for a in range(m + 1))


def laguerre_pair(i: int, j: int):
    """Pair (e coefficient, rational part) of e integral ell_i ell_j e^-u."""
    ci, cj = ell_coeffs(i), ell_coeffs(j)
    ecoef = 0
    integer = 0
    for a, ca in enumerate(ci):
        for b, cb in enumerate(cj):
            ecoef += ca * cb * factorial(a + b)
            integer += ca * cb * exp_tail_integer(a + b)
    return ecoef, -integer


def vp(x: int, p: int) -> int:
    out = 0
    while x % p == 0 and x:
        x //= p
        out += 1
    return out


def prime_divisors(x: int):
    p = 2
    while p * p <= x:
        if x % p == 0:
            yield p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        yield x


def main():
    for q in range(1, 81):
        r = rq_recurrence(q)
        assert r == rq_quotient(q)
        assert odd_lcm(q) % r.denominator == 0

    for n in range(1, 11):
        for i in range(n):
            for j in range(n):
                ecoef, rational = laguerre_pair(i, j)
                assert ecoef == (factorial(i) ** 2 if i == j else 0)
                assert isinstance(rational, int)

    for q in range(1, 50):
        r = rq_recurrence(q)
        D = r.denominator
        for n in range(1, 16):
            row_product = 1
            for i in range(n):
                w = factorial(i) ** 2
                actual = (r * w + laguerre_pair(i, i)[1]).denominator
                predicted = D // gcd(D, w)
                assert actual == predicted
                row_product *= actual
            for p in prime_divisors(row_product):
                predicted_v = sum(max(0, vp(D, p) - 2 * vp(factorial(i), p))
                                  for i in range(n))
                assert vp(row_product, p) == predicted_v
            assert (r + laguerre_pair(0, 0)[1]).denominator == D

    print("Note 1893 compact pi-lift exact ledgers: PASS")


if __name__ == "__main__":
    main()
