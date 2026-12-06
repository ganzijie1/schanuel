#!/usr/bin/env python3
"""Exact checks for Note 1500's residual isotropic-line criterion."""

from math import gcd

from sympy import Matrix, divisor_sigma


def target(alpha, modulus):
    return Matrix([2 * (2 - alpha), -modulus, -modulus, 0])


def q(v):
    x, y = map(int, v)
    return 4 * x * x - 2 * x * y


def regulated_coeff(n, weight):
    value = int(divisor_sigma(n, weight - 1))
    if n % 2 == 0:
        value -= 2**weight * int(divisor_sigma(n // 2, weight - 1))
    return value


for modulus in range(2, 80):
    for alpha in range(-2 * modulus, 2 * modulus + 1):
        vec = target(alpha, modulus)
        content = 0
        for entry in vec:
            content = gcd(content, abs(int(entry)))
        expected = gcd(modulus, 2 * (2 - alpha))
        assert content == expected
        assert q((1, alpha)) == 2 * (2 - alpha)
        assert (content == modulus) == (2 * (2 - alpha) % modulus == 0)

    # Normalized first coefficient forces alpha = 1 modulo M.
    for lift in range(-3, 4):
        alpha = 1 + lift * modulus
        assert gcd(modulus, q((1, alpha))) == gcd(modulus, 2)

# q_B(B^{-1} ell) = q(ell) for representative unimodular changes.
changes = [
    Matrix([[1, 1], [0, 1]]),
    Matrix([[1, 0], [1, 1]]),
    Matrix([[0, 1], [1, 0]]),
    Matrix([[-1, 0], [0, 1]]),
]
Q = Matrix([[4, -1], [-1, 0]])
for alpha in range(-7, 8):
    ell = Matrix([1, alpha])
    base_value = int((ell.T * Q * ell)[0])
    for B in changes:
        assert abs(int(B.det())) == 1
        new_ell = B.inv() * ell
        new_Q = B.T * Q * B
        assert int((new_ell.T * new_Q * new_ell)[0]) == base_value

for weight in range(2, 22, 2):
    assert regulated_coeff(1, weight) == 1

print("isotropic Eisenstein congruence-line audit: passed")
