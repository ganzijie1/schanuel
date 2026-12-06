#!/usr/bin/env python3
"""Numerical and exact finite checks for anisotropic complex Cayley tails."""

import itertools
import math

import mpmath as mp


mp.mp.dps = 80


def tail(x, n):
    return 2*(mp.atanh(x) - sum(x**(2*k + 1)/(2*k + 1) for k in range(n)))


for x in (mp.mpc(1, 2)/5, mp.mpc(-1, 3)/7, mp.mpc(2, -1)/4):
    for n in (20, 40, 80):
        leading = 2*x**(2*n + 1)/((2*n + 1)*(1 - x**2))
        assert abs(tail(x, n)/leading - 1) < 4/n

# A generic anisotropic vector avoids all weight ties in a finite derivative set.
radii = (0.31, 0.47, 0.58)
indices = [a for a in itertools.product(range(4), repeat=3)
           if 0 < sum(a) <= 3]
lambdas = [1.0, math.sqrt(2), math.pi/2]
weights = [sum(2*a[i]*lambdas[i]*math.log(1/radii[i]) for i in range(3))
           for a in indices]
assert min(abs(weights[i] - weights[j])
           for i in range(len(weights)) for j in range(i)) > 1e-8

print("note2197 anisotropic complex tail checks passed")
