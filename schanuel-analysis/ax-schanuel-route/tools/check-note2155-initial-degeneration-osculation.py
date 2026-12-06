#!/usr/bin/env python3
"""Exact checks for Note 2155's initial-form expansion."""

from __future__ import annotations

from fractions import Fraction


def valuation(value, prime):
    value = Fraction(value)

    def vint(number):
        number = abs(number)
        result = 0
        while number and number % prime == 0:
            number //= prime
            result += 1
        return result

    return vint(value.numerator) - vint(value.denominator)


def eval_poly(poly, point):
    result = Fraction(0)
    for alpha, coefficient in poly.items():
        term = Fraction(coefficient)
        for coordinate, exponent in zip(point, alpha):
            term *= coordinate ** exponent
        result += term
    return result


examples = [
    ({(2, 0): 1, (1, 1): -1, (0, 1): 2, (0, 0): 1}, (1, 1)),
    ({(3, 0): 1, (1, 2): 1, (0, 1): -2, (0, 0): 3}, (1, 1)),
]

for prime in (3, 5, 7):
    for poly, slopes in examples:
        weights = {alpha: sum(a*e for a, e in zip(alpha, slopes))
                   for alpha in poly}
        height = max(weights.values())
        face_poly = {alpha: coefficient for alpha, coefficient in poly.items()
                     if weights[alpha] == height}
        gap = height - max(weight for weight in weights.values()
                           if weight < height)
        for scale in (2, 4, 7):
            units = (1, 2)
            point = tuple(Fraction(unit, prime ** (scale*e))
                          for unit, e in zip(units, slopes))
            scaled = eval_poly(poly, point) * prime ** (scale*height)
            initial = eval_poly(face_poly, units)
            error = scaled - initial
            assert valuation(error, prime) >= scale * gap
            scaled_residue = (scaled.numerator
                              * pow(scaled.denominator, -1, prime)) % prime
            initial_residue = (initial.numerator
                               * pow(initial.denominator, -1, prime)) % prime
            assert scaled_residue == initial_residue

print("PASS: Note 2155 initial-form expansion and residue criterion")

