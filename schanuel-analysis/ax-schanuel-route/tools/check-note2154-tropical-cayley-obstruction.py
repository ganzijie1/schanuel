#!/usr/bin/env python3
"""Exact checks for Note 2154's unique tropical face obstruction."""

from __future__ import annotations

import random
from fractions import Fraction


def valuation(value, prime):
    value = Fraction(value)

    def integer_valuation(number):
        number = abs(number)
        answer = 0
        while number and number % prime == 0:
            number //= prime
            answer += 1
        return answer

    return integer_valuation(value.numerator) - integer_valuation(value.denominator)


def evaluate(poly, point):
    answer = Fraction(0)
    for alpha, coefficient in poly.items():
        term = Fraction(coefficient)
        for coordinate, exponent in zip(point, alpha):
            term *= coordinate ** exponent
        answer += term
    return answer


rng = random.Random(2154)
for prime in (2, 3, 5, 7):
    for _ in range(100):
        dimension = 3
        slopes = tuple(rng.randrange(0, 4) for _ in range(dimension))
        if not any(slopes):
            continue
        support = set()
        while len(support) < 8:
            support.add(tuple(rng.randrange(0, 5) for _ in range(dimension)))
        weights = {alpha: sum(e*a for e, a in zip(slopes, alpha))
                   for alpha in support}
        maximum = max(weights.values())
        face = [alpha for alpha in support if weights[alpha] == maximum]
        if len(face) != 1:
            continue
        poly = {alpha: rng.choice((-3, -2, -1, 1, 2, 3))
                for alpha in support}
        # Keep every coefficient a p-adic unit so only denominator slopes
        # determine the exposed face.
        poly = {alpha: coefficient if coefficient % prime else coefficient + 1
                for alpha, coefficient in poly.items()}
        for scale in (5, 9, 13):
            units = [rng.randrange(1, prime) for _ in range(dimension)]
            point = tuple(Fraction(unit, prime ** (scale * slope))
                          for unit, slope in zip(units, slopes))
            value = evaluate(poly, point)
            assert valuation(value, prime) == -scale * maximum

# The direct log(2),log(3) denominator directions expose coordinate faces.
support = {(2, 1), (1, 2), (0, 0)}
face_at_3 = [a for a in support if a[0] == max(x[0] for x in support)]
face_at_2 = [a for a in support if a[1] == max(x[1] for x in support)]
assert len(face_at_3) == 1 and len(face_at_2) == 1

print("PASS: Note 2154 unique-face valuations and coordinate-prime test")

