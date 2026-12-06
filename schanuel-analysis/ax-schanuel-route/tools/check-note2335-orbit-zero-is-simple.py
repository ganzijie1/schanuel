#!/usr/bin/env python3
"""Check the factorization and simple target-orbit Hasse zero."""

from math import comb

import sympy as sp


def hasse_value(prime, argument):
    degree = (prime-1)//2
    choose = 1
    power = 1
    total = 1
    for k in range(degree):
        choose = choose*(degree-k)*pow(k+1, -1, prime) % prime
        power = power*argument % prime
        total = (total+choose*choose*power) % prime
    return total


for prime in list(sp.primerange(5, 5000)):
    if prime % 24 not in (7, 11):
        continue
    degree = (prime-1)//2
    lam = pow(3, -1, prime)
    common_hasse = hasse_value(prime, lam)
    # No supersingular exception occurs in the audited range.
    assert common_hasse != 0
    factor = (pow(1-lam, degree, prime)+1) % prime
    derivative = (-degree*pow(1-lam, degree-1, prime)) % prime
    assert factor == 0
    assert derivative != 0
    assert (-2*degree*pow(1-lam, degree-1, prime)*common_hasse) % prime != 0

print("note2335 target orbit Hasse zero is simple for selected primes below 5000")

