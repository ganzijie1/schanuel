#!/usr/bin/env python3
"""Exact checks for Note 1974's actual-ray contiguous-pencil reduction."""

from itertools import permutations
from math import comb

import sympy as sp


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                out[i + j] += x * y
    return out


def add_scaled(target, source, scalar):
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for i, x in enumerate(source):
        target[i] += scalar * x


def sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def ray_h4_coefficients(n):
    """Coefficients of det(26 A_K + 33 A_(K-1)), K=n+u."""
    moments = [[0] for _ in range(7)]
    falling = [1]
    for k in range(n + 1):
        if k:
            falling = convolve(falling, [n - k + 1, 1])
        local = convolve(falling, [59 * n - 33 * k, 59])
        scalar = (-1) ** k * comb(n, k) ** 2
        power = 1
        for j in range(7):
            add_scaled(moments[j], local, scalar * power)
            power *= k

    determinant = [0]
    for permutation in permutations(range(4)):
        term = [1]
        for i in range(4):
            term = convolve(term, moments[i + permutation[i]])
        add_scaled(determinant, term, sign(permutation))
    while determinant and determinant[-1] == 0:
        determinant.pop()
    return determinant


def moments(n, K, maximum, shift=0):
    out = []
    for j in range(maximum + 1):
        out.append(sum((-1) ** k * sp.binomial(n, k) ** 2
                       * sp.prod(K - shift - t for t in range(k)) * k ** j
                       for k in range(n + 1)))
    return out


def check_contiguous_identity_and_pencil():
    z = sp.symbols("z")
    for n in range(4, 9):
        K = n + 3
        fk = sum((-1) ** k * sp.binomial(n, k) ** 2
                 * sp.prod(K - t for t in range(k)) * z ** k
                 for k in range(n + 1))
        corrected = sp.expand(59 * K * fk - 33 * z * sp.diff(fk, z))
        fkm1 = sum((-1) ** k * sp.binomial(n, k) ** 2
                   * sp.prod(K - 1 - t for t in range(k)) * z ** k
                   for k in range(n + 1))
        assert sp.expand(corrected - K * (26 * fk + 33 * fkm1)) == 0

        d = 4
        mu = moments(n, K, 2 * d - 1)
        mu_minus = moments(n, K, 2 * d - 2, shift=1)
        A = sp.Matrix([[mu[i + j] for j in range(d)] for i in range(d)])
        S = sp.Matrix([[mu[i + j + 1] for j in range(d)] for i in range(d)])
        B = sp.Matrix([[mu_minus[i + j] for j in range(d)] for i in range(d)])
        assert B == A - S / K
        a, b = sp.symbols("a b")
        J = A.inv() * S
        assert sp.factor((a * A + b * B).det()
                         - A.det() * (((a + b) * sp.eye(d) - b * J / K).det())) == 0


def check_falling_identities():
    K = sp.symbols("K")
    for k in range(9):
        fall = sp.prod(K - t for t in range(k))
        next_fall = sp.prod(K - t for t in range(k + 1))
        assert sp.expand((59 * K - 33 * k) * fall
                         - (59 * next_fall + 26 * k * fall)) == 0
    for p in range(7):
        for q in range(7):
            lhs = sp.prod(K - t for t in range(p)) * sp.prod(K - t for t in range(q))
            rhs = sum(sp.binomial(p, r) * sp.binomial(q, r) * sp.factorial(r)
                      * sp.prod(K - t for t in range(p + q - r))
                      for r in range(min(p, q) + 1))
            assert sp.expand(lhs - rhs) == 0


def check_positive_diagonal_plus_skew_theorem():
    # Exact rational instances of the conditional principal-minor argument.
    for d in range(2, 8):
        diagonal = [sp.Rational(2 * i + 1, i + 2) for i in range(d)]
        matrix = sp.diag(*diagonal)
        for i in range(d - 1):
            value = sp.Rational(i + 2, 2 * i + 3)
            matrix[i, i + 1] = value
            matrix[i + 1, i] = -value
        for size in range(1, d + 1):
            for indices in __import__('itertools').combinations(range(d), size):
                principal = matrix.extract(indices, indices).det()
                assert principal > 0
        a, b = sp.symbols("a b")
        polynomial = sp.Poly((a * sp.eye(d) + b * matrix).det(), a, b)
        assert all(coefficient > 0 for coefficient in polynomial.coeffs())


def check_ray_coefficient_evidence():
    # Complete moderate range plus the larger exact checkpoints used in the note.
    for n in list(range(4, 31)) + [50, 75, 100, 125, 150, 200]:
        coefficients = ray_h4_coefficients(n)
        assert coefficients
        assert min(coefficients) > 0


if __name__ == "__main__":
    check_contiguous_identity_and_pencil()
    check_falling_identities()
    check_positive_diagonal_plus_skew_theorem()
    check_ray_coefficient_evidence()
    print("Note 1974 actual-ray contiguous-pencil checks: PASS")
