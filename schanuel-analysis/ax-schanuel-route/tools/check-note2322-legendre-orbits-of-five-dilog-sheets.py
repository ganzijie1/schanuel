#!/usr/bin/env python3
"""Check the Legendre S3 orbits behind the five dilogarithm sheets."""

from fractions import Fraction
from math import comb

import sympy as sp


def orbit(value):
    return {
        value,
        1-value,
        1/value,
        1/(1-value),
        value/(value-1),
        (value-1)/value,
    }


def j_invariant(value):
    return 256*(1-value+value*value)**3/(value*value*(1-value)**2)


orbit_two = orbit(Fraction(2))
orbit_three = orbit(Fraction(3))
assert orbit_two == {Fraction(2), Fraction(-1), Fraction(1, 2)}
assert orbit_three == {
    Fraction(3), Fraction(-2), Fraction(1, 3), Fraction(-1, 2),
    Fraction(3, 2), Fraction(2, 3),
}
assert {j_invariant(value) for value in orbit_two} == {Fraction(1728)}
assert {j_invariant(value) for value in orbit_three} == {Fraction(21952, 9)}
assert {Fraction(1, 3), Fraction(2, 3), Fraction(-1, 2)} < orbit_three
assert Fraction(1, 2) in orbit_two


def hasse(value, prime):
    middle = (prime-1)//2
    numerator = value.numerator % prime
    denominator = value.denominator % prime
    reduced = numerator*pow(denominator, -1, prime) % prime
    return sum(comb(middle, k)**2*pow(reduced, k, prime)
               for k in range(middle+1)) % prime


# Supersingularity, hence Hasse vanishing, is constant on each S3 orbit.
for prime in list(sp.primerange(5, 200)):
    for representative in (Fraction(2), Fraction(3)):
        if any(value.denominator % prime == 0 for value in orbit(representative)):
            continue
        vanishings = {hasse(value, prime) == 0
                      for value in orbit(representative)}
        assert len(vanishings) == 1


# The CM chart lambda=-1 has an exact parity collapse at every order.
for order in range(20):
    value = sum((-1)**k*comb(order, k)**2 for k in range(order+1))
    expected = (0 if order % 2 else
                (-1)**(order//2)*comb(order, order//2))
    assert value == expected

print("note2322 Legendre orbits, Hasse covariance, and CM parity verified")

