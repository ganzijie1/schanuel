#!/usr/bin/env python3
"""Check the finite-character cancellation of the modular dilog sheets."""

from fractions import Fraction
from math import comb

import sympy as sp


def evaluate_hasse(value, prime):
    order = (prime-1)//2
    reduced = value.numerator*pow(value.denominator, -1, prime) % prime
    return sum(comb(order, k)**2*pow(reduced, k, prime)
               for k in range(order+1)) % prime


for prime in list(sp.primerange(5, 1000)):
    order = (prime-1)//2
    h13 = evaluate_hasse(Fraction(1, 3), prime)
    h23 = evaluate_hasse(Fraction(2, 3), prime)
    hm12 = evaluate_hasse(Fraction(-1, 2), prime)
    h12 = evaluate_hasse(Fraction(1, 2), prime)

    chi_minus_one = int(sp.legendre_symbol(-1, prime))
    chi_six = int(sp.legendre_symbol(6, prime))
    assert h23 == chi_minus_one*h13 % prime
    assert hm12 == chi_six*h13 % prime

    orbit_three_weighted = (h13-h23+2*hm12) % prime
    if prime % 24 in (7, 11):
        assert orbit_three_weighted == 0
        assert h12 == 0
    else:
        # The character coefficient is nonzero; if the common Hasse factor
        # itself vanishes, the weighted value may still vanish.
        coefficient = 1-chi_minus_one+2*chi_six
        assert orbit_three_weighted == coefficient*h13 % prime

print("note2323 character cancellation on prime classes 7 and 11 mod 24 verified")

