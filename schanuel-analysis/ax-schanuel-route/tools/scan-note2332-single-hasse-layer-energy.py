#!/usr/bin/env python3
"""Energy ledger for the first Hasse--Hecke sign layer."""

from math import log

import sympy as sp


def sign_multiplicity(degree):
    reflection = 1 if degree % 2 == 0 else 0
    cycle = (1, -1, 0)[degree % 3]
    return (degree+1-3*reflection+2*cycle)//6


print("N content/N^2 ratio-to-1/24")
for maximum in (100, 300, 1000, 3000, 10000, 30000, 100000):
    content = sum(
        sign_multiplicity((prime-1)//2)*log(prime)
        for prime in sp.primerange(5, 2*maximum+1)
        if prime % 24 in (7, 11)
    )
    print(maximum, f"{content/maximum**2:.12f}",
          f"{24*content/maximum**2:.12f}")

