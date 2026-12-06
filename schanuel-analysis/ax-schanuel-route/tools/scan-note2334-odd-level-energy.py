#!/usr/bin/env python3
"""Compare first-level and higher odd Frobenius Hasse energy."""

from math import log

import sympy as sp


def sign_multiplicity(degree):
    reflection = 1 if degree % 2 == 0 else 0
    cycle = (1, -1, 0)[degree % 3]
    return (degree+1-3*reflection+2*cycle)//6


print("N first/N^2 higher-odd/N^2")
for maximum in (1000, 3000, 10000, 30000, 100000, 300000):
    first = 0.0
    higher = 0.0
    # p^s <= 2N; only p=7,11 mod 24 are retained.
    for prime in sp.primerange(5, 2*maximum+1):
        if prime % 24 not in (7, 11):
            continue
        power = prime
        level = 1
        while power <= 2*maximum:
            contribution = sign_multiplicity((power-1)//2)*log(prime)
            if level == 1:
                first += contribution
            elif level % 2 == 1:
                higher += contribution
            if power > 2*maximum//prime:
                break
            power *= prime
            level += 1
    print(maximum, f"{first/maximum**2:.12f}",
          f"{higher/maximum**2:.12f}")

