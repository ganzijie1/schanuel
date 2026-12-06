#!/usr/bin/env python3
"""Check primitive neutrality of pure powers of affine integer forms."""

from functools import reduce
from math import comb, gcd


for first, second in ((2, 3), (5, -7), (11, 19), (1, 37)):
    assert gcd(abs(first), abs(second)) == 1
    for power in range(1, 15):
        coefficients = [comb(power, index)*first**index*second**(power-index)
                        for index in range(power+1)]
        content = reduce(gcd, (abs(value) for value in coefficients))
        assert content == 1
        assert coefficients[0] == second**power
        assert coefficients[-1] == first**power

print("note2337 pure affine tensor powers remain primitive")

