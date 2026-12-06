#!/usr/bin/env python3
"""Exact modular checks for Q_n(B), Lucas digits, and middle roots."""

from math import comb

import sympy as sp


def qmod(base, order, prime):
    choose = 1
    total = 1
    power = 1
    for k in range(order):
        choose = choose*(order-k)*pow(k+1, -1, prime) % prime
        power = power*base % prime
        total = (total+choose*choose*power) % prime
    return total


def digits(number, prime):
    result = []
    while number:
        result.append(number % prime)
        number //= prime
    return result or [0]


# Lucas factorization Q_n(B) = product Q_digit(B) modulo p.
for prime in (3, 5, 7, 11, 13):
    for base in (2, 3, 5):
        for order in range(prime**2):
            direct = sum(comb(order, k)**2*base**k
                         for k in range(order+1)) % prime
            lucas = 1
            for digit in digits(order, prime):
                lucas = lucas*qmod(base, digit, prime) % prime
            assert direct == lucas


# Root symmetry d <-> p-1-d.  The exact multiplier is
# (B-1)^(-2d), so only its nonvanishing is needed here.
for prime in list(sp.primerange(5, 200)):
    for base in (2, 3):
        roots = {d for d in range(prime) if qmod(base, d, prime) == 0}
        assert roots == {prime-1-d for d in roots}


# For B=2 the middle Hasse root is the j=1728 supersingular criterion.
for prime in list(sp.primerange(5, 1000)):
    middle = (prime-1)//2
    assert (qmod(2, middle, prime) == 0) == (prime % 4 == 3)


simultaneous = []
for prime in list(sp.primerange(5, 2000)):
    middle = (prime-1)//2
    if qmod(2, middle, prime) == qmod(3, middle, prime) == 0:
        simultaneous.append(prime)
assert simultaneous == [23, 191, 239, 503, 911, 1151, 1871]

print("note2319 Lucas roots and simultaneous supersingular primes verified")

