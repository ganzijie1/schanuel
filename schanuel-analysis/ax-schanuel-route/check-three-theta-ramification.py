"""Verify that the three-theta product cuts out the j=1728 fibre."""

from fractions import Fraction
from math import prod

import sympy as sp


lam = sp.symbols("lam")
delta = lam**2 - lam + 1
cusp = lam * (1 - lam)
q = -2 + 3 * lam + 3 * lam**2 - 2 * lam**3

assert sp.expand(q + (lam - 2) * (lam + 1) * (2 * lam - 1)) == 0
assert sp.expand(q**2 - (4 * delta**3 - 27 * cusp**2)) == 0

j = 256 * delta**3 / (lam**2 * (1 - lam)**2)
assert sp.factor(j - 1728 - 64 * q**2 / (lam**2 * (1 - lam)**2)) == 0

left_orbit = [Fraction(-1), Fraction(2), Fraction(1, 2)]
right_orbit = [
    Fraction(-1, 2),
    Fraction(3, 2),
    Fraction(-2),
    Fraction(2, 3),
    Fraction(3),
    Fraction(1, 3),
]


def q_value(value: Fraction) -> Fraction:
    return (-2 + 3 * value + 3 * value**2 - 2 * value**3)


assert [q_value(value) for value in left_orbit] == [0, 0, 0]
assert [q_value(value) for value in right_orbit] == [
    Fraction(-5, 2),
    Fraction(5, 2),
    Fraction(20),
    Fraction(20, 27),
    Fraction(-20),
    Fraction(-20, 27),
]
assert prod(q_value(value) for value in right_orbit) != 0

# The three roots are simple, hence give ramification order exactly two
# after q is squared in j-1728.
q_prime = sp.diff(q, lam)
assert all(q_prime.subs(lam, sp.Rational(value.numerator, value.denominator)) != 0
           for value in left_orbit)

print("three-theta product is the simple anti-invariant above the j=1728 branch fibre")
