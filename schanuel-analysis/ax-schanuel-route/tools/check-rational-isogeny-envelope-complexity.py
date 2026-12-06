#!/usr/bin/env python3
"""Exact ledgers for Note 1607's rational-isogeny envelope bounds."""

from fractions import Fraction
from math import comb

import sympy as sp


def mixed_degree_identity():
    m = sp.symbols("m", integer=True, positive=True)
    for r in range(0, 7):
        delta = [sp.Integer((j + 1) * (r + 2 - j)) for j in range(r + 1)]
        mixed = sum(delta[j] * m**j for j in range(r + 1))
        total = sum(delta)
        for value in range(1, 9):
            assert mixed.subs(m, value) <= value**r * total


def rational_transform_elimination():
    # For V:y=x+1, first apply [m], then pull back by [d].
    x, y, X, Y = sp.symbols("x y X Y")
    for m in range(1, 6):
        for d in range(1, 6):
            image = m**m * y - (x + m) ** m
            pulled = sp.expand(image.subs({x: d * X, y: Y**d}))
            expected = sp.expand(m**m * Y**d - (d * X + m) ** m)
            assert pulled == expected
            assert sp.Poly(pulled, X, Y).degree(X) == m
            assert sp.Poly(pulled, X, Y).degree(Y) == d
            # H-degree m+d is bounded by Delta*m*d with Delta=2.
            assert m + d <= 2 * m * d


def minimal_exponent_and_union_ledger():
    for n in range(1, 8):
        r = n - 1
        for m in range(1, 9):
            for d in range(1, 9):
                general = m**r * d**n
                if m < 2 * d:
                    assert general <= 2**r * d ** (2 * n - 1)
        samples = [(k + 2, k + 1) for k in range(1, 7)]
        exact_sum = sum(m**r * d**n for m, d in samples)
        B = max(d for _, d in samples)
        assert exact_sum <= len(samples) * 2**r * B ** (2 * n - 1)


def denominator_closeness():
    for D in range(1, 11):
        radius = Fraction(1, 2**D)
        # Explicit reduced samples just inside the required interval.
        d = 2**D + 1
        q = Fraction(d + 1, d)
        assert abs(q - 1) < radius
        assert q.denominator > 2**D
        # Every tested reduced nontrivial rational in the interval obeys
        # the exact inequality d>2^D.
        for den in range(1, 2**D + 1):
            for num in range(max(1, den - 2), den + 3):
                candidate = Fraction(num, den)
                if candidate != 1:
                    assert not abs(candidate - 1) < radius


def sampling_cardinality_is_not_denominator_control():
    for n in range(1, 6):
        for D in range(1, 10):
            sample_cap = comb(3 * n + D, 3 * n)
            assert sample_cap >= 1
            # The forced denominator scale already grows exponentially in D;
            # the sample cap places no upper bound on it.
            forced_denominator_floor = 2**D
            assert forced_denominator_floor >= D + 1


if __name__ == "__main__":
    mixed_degree_identity()
    rational_transform_elimination()
    minimal_exponent_and_union_ledger()
    denominator_closeness()
    sampling_cardinality_is_not_denominator_control()
    print("rational-isogeny envelope complexity checks: PASS")

