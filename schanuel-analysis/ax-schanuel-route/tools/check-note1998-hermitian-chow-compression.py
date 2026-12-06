#!/usr/bin/env python3
"""Finite audits for the Hermitian compression lemma in Note 1998."""

from fractions import Fraction
import itertools
import math


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def mul(x, y):
    """Multiply in Q(sqrt(2),i), basis 1,s,i,is."""
    a, b, c, d = x
    e, f, g, h = y
    return (
        a * e + 2 * b * f - c * g - 2 * d * h,
        a * f + b * e - c * h - d * g,
        a * g + c * e + 2 * b * h + 2 * d * f,
        a * h + b * g + c * f + d * e,
    )


def conjugate(x):
    a, b, c, d = x
    return a, b, -c, -d


def embed(x, sqrt_sign=1, i_sign=1):
    a, b, c, d = x
    root = sqrt_sign * math.sqrt(2)
    return float(a + b * root) + i_sign * 1j * float(c + d * root)


def hermitian_scalar(vector):
    total = (Fraction(0),) * 4
    for value in vector:
        total = add(total, mul(value, conjugate(value)))
    return total


def check_exact_positivity_and_place_pairing():
    vectors = [
        [(Fraction(1), Fraction(1), Fraction(2), Fraction(-1)),
         (Fraction(3), Fraction(-2), Fraction(1), Fraction(1))],
        [(Fraction(0), Fraction(0), Fraction(0), Fraction(0))],
    ]
    for vector in vectors:
        scalar = hermitian_scalar(vector)
        selected = embed(scalar)
        norm_square = sum(abs(embed(value)) ** 2 for value in vector)
        assert abs(selected.imag) < 1e-12
        assert abs(selected.real - norm_square) < 1e-10
        assert (scalar == (Fraction(0),) * 4) == all(
            value == (Fraction(0),) * 4 for value in vector
        )

    vector = vectors[0]
    scalar = hermitian_scalar(vector)
    M = len(vector)
    for sqrt_sign, i_sign in itertools.product((1, -1), repeat=2):
        scalar_size = abs(embed(scalar, sqrt_sign, i_sign))
        left = max(abs(embed(value, sqrt_sign, i_sign)) for value in vector)
        # tau(c(value)) is the conjugate-place evaluation.
        right = max(abs(embed(value, sqrt_sign, -i_sign)) for value in vector)
        assert scalar_size <= M * left * right + 1e-10


def valuation(number, prime):
    if number == 0:
        return math.inf
    numerator, denominator = abs(number.numerator), number.denominator
    answer = 0
    while numerator % prime == 0:
        numerator //= prime
        answer += 1
    while denominator % prime == 0:
        denominator //= prime
        answer -= 1
    return answer


def check_nonarchimedean_max_bound():
    samples = [
        [Fraction(1, 6), Fraction(5, 12), Fraction(7, 18)],
        [Fraction(9, 25), Fraction(3, 10)],
    ]
    for vector in samples:
        scalar = sum(value * value for value in vector)
        for prime in (2, 3, 5, 7):
            # v(sum eta_i^2) >= min_i 2v(eta_i), equivalently the local
            # absolute value of the sum is bounded by the largest term.
            assert valuation(scalar, prime) >= min(
                2 * valuation(value, prime) for value in vector
            )


def check_logarithmic_threshold_shape():
    # A toy rational packet: the Hermitian scalar cannot violate its own
    # product-formula bound unless it is zero.
    for vector in ([Fraction(1, 30), Fraction(1, 42)],
                   [Fraction(2, 9), Fraction(5, 14)]):
        scalar = sum(value * value for value in vector)
        selected_gain = -math.log(float(scalar))
        denominator_loss = math.log(scalar.denominator)
        numerator_gain = -math.log(scalar.numerator)
        # -log(S)=log(denominator)-log(numerator), the rational product formula.
        assert abs(selected_gain - (denominator_loss + numerator_gain)) < 1e-12
        assert selected_gain <= denominator_loss + 1e-12


if __name__ == "__main__":
    check_exact_positivity_and_place_pairing()
    check_nonarchimedean_max_bound()
    check_logarithmic_threshold_shape()
    print("Note 1998 Hermitian Chow compression audit: PASS")
