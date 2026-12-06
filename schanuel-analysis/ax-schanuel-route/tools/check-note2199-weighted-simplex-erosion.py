#!/usr/bin/env python3
"""Finite weighted-simplex erosion checks for Note 2199."""

from itertools import product


def simplex_points(weights, H):
    bounds = [H // weight for weight in weights]
    return {alpha for alpha in product(*(range(bound + 1) for bound in bounds))
            if sum(weight*a for weight, a in zip(weights, alpha)) <= H}


for weights in ((1, 1), (2, 3, 5), (1, 2, 4, 7)):
    dimension = len(weights)
    for H in (20, 30, 40):
        columns = simplex_points(weights, H)
        # A finite support with declared maximal weighted degree dF.
        support = {tuple(0 for _ in weights)}
        for i in range(min(2, dimension)):
            exponent = [0]*dimension
            exponent[i] = 2
            support.add(tuple(exponent))
        dF = max(sum(weights[i]*alpha[i] for i in range(dimension))
                 for alpha in support)
        shifts = simplex_points(weights, H - dF)
        for shift in shifts:
            for exponent in support:
                target = tuple(shift[i] + exponent[i] for i in range(dimension))
                assert target in columns

print("note2199 weighted-simplex erosion checks passed")
