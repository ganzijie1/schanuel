#!/usr/bin/env python3
"""Exact checks for Note 2057's complete beta-compound collapse."""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import factorial, prod

import sympy as sp


def derangement_mod(n: int, p: int) -> int:
    value = 1
    for k in range(1, n + 1):
        value = (k * value + (-1) ** k) % p
    return value


def terminal_data(p: int) -> tuple[int, int]:
    d = 1
    values = [d]
    for r in range(1, p):
        d = (r * d + (-1) ** r) % p
        values.append(d)
    x = values[p - 1]
    c = -x % p
    for r in range(1, p):
        c = (values[r - 1] + r * c) % p
    return x, c


def check_beta_weight() -> None:
    total = sum(Fraction(1, prod(range(s + 8, s + 13))) for s in range(59))
    assert total == Fraction(183313, 5809446720)
    assert sp.factorint(total.numerator) == {13: 1, 59: 1, 239: 1}
    assert Fraction(1, prod(range(8, 13))) == Fraction(1, 95040)


def check_terminal_determinants() -> None:
    x, kappa, ell = sp.symbols("X K L")
    d = {1: x}
    c = {1: kappa}
    e = {1: ell}
    for depth in range(2, 7):
        residue = -(depth - 1)
        sign = (-1) ** depth
        d[depth] = sp.expand((d[depth - 1] - sign) / residue)
        c[depth] = sp.expand((c[depth - 1] - d[depth]) / residue)
        e[depth] = sp.expand((e[depth - 1] - c[depth]) / residue)
    fac = {
        depth: sp.Rational((-1) ** depth, factorial(depth - 1))
        for depth in range(1, 7)
    }
    expected = (
        (6 * kappa + 5 * x**2 - 5 * x) / 216,
        (12 * kappa + 5 * x**2 - 3 * x - 2) / 6912,
    )
    for start, target in zip((1, 2), expected):
        depths = range(start, start + 4)
        matrix = sp.Matrix([
            [d[j] for j in depths],
            [c[j] for j in depths],
            [fac[j] for j in depths],
            [e[j] for j in depths],
        ])
        assert sp.factor(matrix.det() - target) == 0

    t0 = 6 * kappa + 5 * x**2 - 5 * x
    t1 = 12 * kappa + 5 * x**2 - 3 * x - 2
    resultant = sp.factor(sp.resultant(t0, t1, kappa))
    assert sp.expand(resultant + 6 * (x - 1) * (5 * x - 2)) == 0


def factorial_units(limit: int, p: int, precision: int):
    modulus = p**precision
    valuations = [0] * (limit + 1)
    units = [1] * (limit + 1)
    for n in range(1, limit + 1):
        value = n
        valuation = 0
        while value % p == 0:
            value //= p
            valuation += 1
        valuations[n] = valuations[n - 1] + valuation
        units[n] = units[n - 1] * value % modulus
    return valuations, units


def determinant_mod(matrix, modulus: int) -> int:
    total = 0
    for permutation in permutations(range(4)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(4) for j in range(i + 1, 4)
        )
        term = 1
        for row, column in enumerate(permutation):
            term = term * matrix[row][column] % modulus
        total = (total + (-1) ** inversions * term) % modulus
    return total


def direct_filtered_lead(p: int, epsilon: int, precision: int = 7) -> int:
    """Compute p^-4 det(pG) mod p directly, with A=B=1."""
    modulus = p**precision
    length = 59 * p
    b = 7 * p + epsilon
    q = 4 * p
    limit = 72 * p + 10
    valuations, units = factorial_units(limit, p, precision)

    derangements = [0] * (limit + 1)
    factorials = [1] * (limit + 1)
    derangements[0] = 1
    for n in range(1, limit + 1):
        derangements[n] = (
            n * derangements[n - 1] + (-1) ** n
        ) % modulus
        factorials[n] = factorials[n - 1] * n % modulus

    beta = [[0] * 4 for _ in range(length)]
    for j in range(length):
        for a in range(4):
            left = j + b
            middle = q + a
            right = j + b + q + a + 1
            valuation = (
                valuations[left] + valuations[middle]
                - valuations[right] + 1
            )
            assert valuation >= 0
            unit = units[left] * units[middle] % modulus
            unit = unit * pow(units[right], -1, modulus) % modulus
            beta[j][a] = unit * pow(p, valuation, modulus) % modulus

    matrix = [[0] * 4 for _ in range(4)]
    for row, m in enumerate((1, 2, 3, 4)):
        for j in range(length):
            n = m * p + j
            moment = (-1) ** n * (derangements[n] - factorials[n]) % modulus
            for a in range(4):
                matrix[row][a] = (
                    matrix[row][a] + moment * beta[j][a]
                ) % modulus
    determinant = determinant_mod(matrix, modulus)
    assert determinant % p**4 == 0
    return determinant // p**4 % p


def predicted_lead(p: int, epsilon: int) -> int:
    x, kappa = terminal_data(p)
    s59 = Fraction(183313, 5809446720)
    u0 = Fraction(1, 95040)
    if epsilon == 0:
        numerator = (6 * kappa + 5 * x * x - 5 * x) % p
        terminal = numerator * pow(216, -1, p) % p
    else:
        numerator = (12 * kappa + 5 * x * x - 3 * x - 2) % p
        terminal = numerator * pow(6912, -1, p) % p
    s_mod = s59.numerator * pow(s59.denominator, -1, p) % p
    u_mod = u0.numerator * pow(u0.denominator, -1, p) % p
    return -2 * pow(24, 4, p) * pow(s_mod, 3, p) * u_mod * terminal % p


def check_direct_formula() -> None:
    for p in (71, 73, 79, 83, 239):
        for epsilon in (0, 1):
            assert direct_filtered_lead(p, epsilon) == predicted_lead(p, epsilon)
    assert predicted_lead(239, 0) == predicted_lead(239, 1) == 0


def check_finite_scan() -> None:
    zeros0 = []
    zeros1 = []
    simultaneous = []
    for p in list(sp.primerange(71, 20000)):
        x, kappa = terminal_data(p)
        z0 = (6 * kappa + 5 * x * x - 5 * x) % p == 0
        z1 = (12 * kappa + 5 * x * x - 3 * x - 2) % p == 0
        if z0:
            zeros0.append(p)
        if z1:
            zeros1.append(p)
        if z0 and z1:
            simultaneous.append(p)
    assert zeros0 == [599, 3491]
    assert zeros1 == [1559]
    assert simultaneous == []


def main() -> None:
    check_beta_weight()
    check_terminal_determinants()
    check_direct_formula()
    check_finite_scan()
    print("PASS: Note 2057 complete beta-compound collapse")
    print("  all fourth-compound terms collapse to one 4x4 filtered determinant")
    print("  its leading terms are the explicit terminal scalars T0 and T1")
    print("  direct p-adic sums match the closed formula, including p=239")
    print("  no simultaneous terminal zero occurs below 20000")


if __name__ == "__main__":
    main()
