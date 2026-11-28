#!/usr/bin/env python3
"""Exact p=5, depth<=2 Frobenius-path computation at z=1/3."""

from fractions import Fraction
from itertools import combinations
from math import log

import sympy as sp


P = 5
N = 10
MODULUS = P**N


def vp_int(value: int, p: int = P) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    result = 0
    while value % p == 0:
        value //= p
        result += 1
    return result


def vp(value: Fraction, p: int = P) -> int:
    return vp_int(value.numerator, p) - vp_int(value.denominator, p)


def fraction_mod(value: Fraction, precision: int = N, p: int = P) -> int:
    numerator, denominator = value.numerator, value.denominator
    while numerator % p == 0 and denominator % p == 0:
        numerator //= p
        denominator //= p
    if denominator % p == 0:
        raise ValueError("value is not p-adically integral")
    modulus = p**precision
    return numerator * pow(denominator, -1, modulus) % modulus


def padic_log_unit(value: Fraction, target: int, p: int = P) -> Fraction:
    """log_p(value), using log(value^(p-1))/(p-1)."""
    u = value ** (p - 1) - 1
    u_valuation = vp(u, p)
    cutoff = 1
    while cutoff * u_valuation - int(log(cutoff, p)) < target:
        cutoff += 1
    total = sum(
        (
            (-1) ** (term + 1) * u**term / Fraction(term)
            for term in range(1, cutoff + 1)
        ),
        Fraction(),
    )
    return total / Fraction(p - 1)


def local_j01(a: Fraction, b: Fraction, target: int, p: int = P) -> Fraction:
    """Ordered outer-first integral int_a^b omega0 omega1."""
    delta = b - a
    delta_valuation = vp(delta, p)
    cutoff = 1
    while (
        (cutoff + 1) * delta_valuation
        - 2 * int(log(cutoff + 1, p))
        < target
    ):
        cutoff += 1

    total = Fraction()
    one_minus_a = 1 - a
    for degree in range(1, cutoff + 1):
        for first_degree in range(1, degree + 1):
            second_degree = degree - first_degree
            total += (
                (-1) ** second_degree
                * delta ** (degree + 1)
                / Fraction(
                    first_degree
                    * (degree + 1)
                    * one_minus_a**first_degree
                    * a ** (second_degree + 1)
                )
            )
    return total


def modified_li2_measure(level: int, precision: int = N, p: int = P) -> int:
    """Riemann sum for L_2^(p)(1/3) modulo p^precision."""
    modulus = p**precision
    z = pow(3, -1, modulus)
    cells = p**level
    denominator_inverse = pow((1 - pow(z, cells, modulus)) % modulus, -1, modulus)
    total = 0
    z_power = 1
    for residue in range(1, cells + 1):
        z_power = z_power * z % modulus
        if residue % p:
            total = (
                total + pow(residue, -2, modulus) * z_power
            ) % modulus
    return total * denominator_inverse % modulus


def left_translation(a: int, b: int, c: int) -> sp.Matrix:
    return sp.Matrix(
        [[1, 0, 0, 0], [a, 1, 0, 0], [b, 0, 1, 0], [c, 0, a, 1]]
    )


def right_translation(a: int, b: int, c: int) -> sp.Matrix:
    return sp.Matrix(
        [[1, 0, 0, 0], [a, 1, 0, 0], [b, 0, 1, 0], [c, b, 0, 1]]
    )


def determinantal_valuations(matrix: sp.Matrix, p: int = P) -> tuple[int, ...]:
    result = []
    for size in range(1, matrix.rows + 1):
        valuations = []
        for rows in combinations(range(matrix.rows), size):
            for columns in combinations(range(matrix.cols), size):
                valuations.append(vp_int(int(matrix.extract(rows, columns).det()), p))
        result.append(min(valuations))
    return tuple(result)


def main():
    z = Fraction(1, 3)
    a = z**P
    b = z
    work_target = N + 6

    d0 = padic_log_unit(b / a, work_target)
    d1 = padic_log_unit((1 - a) / (1 - b), work_target)
    j01 = local_j01(a, b, work_target)
    j10 = d0 * d1 - j01

    original = [d0, d1, j01, j10]
    assert [fraction_mod(x) for x in original] == [
        5245880,
        7841790,
        5023725,
        4223350,
    ]
    assert [vp(x) for x in original] == [1, 1, 2, 2]

    x3 = -d0
    x6 = -2 * d0 - d1
    i36 = d0 * d0 + j01
    i63 = d0 * d0 + j10
    antisymmetric = i36 - i63
    transformed = [x3, x6, i36, i63, antisymmetric]
    assert [fraction_mod(x) for x in transformed] == [
        4519745,
        1197700,
        4185625,
        3385250,
        800375,
    ]
    assert [vp(x) for x in transformed] == [1, 2, 4, 3, 3]

    f5 = padic_log_unit((1 - z) ** P / (1 - z**P), work_target)
    assert fraction_mod(f5) == 9548670
    assert vp(f5) == 1

    # The measure approximation has error p^level; multiplying by p^2
    # gives h5 modulo p^(level+2).
    modified_level8 = modified_li2_measure(8)
    modified_level9 = modified_li2_measure(9)
    h5_level8 = P * P * modified_level8 % MODULUS
    h5_level9 = P * P * modified_level9 % MODULUS
    assert h5_level8 == h5_level9 == 300600
    assert vp_int(h5_level8) == 2

    inverse_two = pow(2, -1, MODULUS)
    bch = (
        fraction_mod(i36)
        - fraction_mod(x3) * fraction_mod(x6) * inverse_two
    ) % MODULUS
    assert bch == 5283000
    assert vp_int(bch) == 3

    endpoint = right_translation(
        fraction_mod(x3), fraction_mod(x6), fraction_mod(i36)
    )
    gauge = left_translation(0, (-fraction_mod(f5)) % MODULUS, h5_level8)
    assert endpoint.det() == 1
    assert gauge.det() == 1

    diagonal = sp.diag(1, P, P, P * P)
    frobenius = gauge * diagonal * endpoint
    frobenius_mod = frobenius.applyfunc(lambda value: int(value) % MODULUS)
    assert frobenius_mod == sp.Matrix(
        [
            [1, 0, 0, 0],
            [3067475, 5, 0, 0],
            [6205455, 0, 5, 0],
            [7284975, 645625, 0, 25],
        ]
    )
    assert determinantal_valuations(frobenius_mod) == (0, 1, 2, 4)
    smith_exponents = (0, 1, 1, 2)
    determinants = determinantal_valuations(frobenius_mod)
    assert smith_exponents == (
        determinants[0],
        determinants[1] - determinants[0],
        determinants[2] - determinants[1],
        determinants[3] - determinants[2],
    )

    print("PASS: p=5 endpoint Coleman transport modulo 5^10")
    print("PASS: tangential KZ gauge f5 and h5 are integral")
    print("PASS: Frobenius Smith exponents are (0,1,1,2)")
    print("PASS: ordered and BCH lattices are isomorphic over Z_5")


if __name__ == "__main__":
    main()
