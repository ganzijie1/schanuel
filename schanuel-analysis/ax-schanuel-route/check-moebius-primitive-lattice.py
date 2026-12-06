"""Verify finite instances of the Moebius-to-primitive lattice merging."""

from math import gcd

from sympy import divisors, mobius


def merged_coefficient(first: int, second: int) -> int:
    return sum(int(mobius(d)) for d in divisors(gcd(abs(first), abs(second))))


for first in range(1, 80, 2):
    for second in range(-80, 81):
        assert merged_coefficient(first, second) == int(gcd(first, second) == 1)

for first in range(1, 80, 2):
    for second in range(-79, 80, 2):
        assert merged_coefficient(first, second) == int(gcd(first, second) == 1)

# Q=2: the normalized two-dimensional Walsh transform has determinant one.
import sympy as sp

walsh = sp.Matrix([
    [1, 1, 1, 1],
    [1, 1, -1, -1],
    [1, -1, 1, -1],
    [1, -1, -1, 1],
])
assert abs(int(walsh.det())) == 16
assert abs(sp.det(walsh / 2)) == 1

print("Moebius labels merge to primitive lattice points; normalized Q=2 DFT is unimodular")
