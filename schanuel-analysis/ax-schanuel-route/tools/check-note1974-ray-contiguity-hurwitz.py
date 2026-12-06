#!/usr/bin/env python3
"""Exact audit for Note 1974's ray contiguity and quartic Hurwitz pencil."""

from itertools import permutations
from math import comb

import sympy as sp
from flint import fmpz_poly


def falling(value, order):
    answer = 1
    for j in range(order):
        answer *= value - j
    return answer


def multiply_bivariate(left, right):
    """Multiply t-polynomials whose coefficients are fmpz_poly in u."""
    answer = [fmpz_poly() for _ in range(len(left) + len(right) - 1)]
    for i, p in enumerate(left):
        for j, q in enumerate(right):
            answer[i + j] += p * q
    return answer


def mixed_quartic_coefficients(n):
    """Coefficients C_j(u) of det(M_x+t M_{x-1}), x=n+u, d=4."""
    falling_x = []
    falling_x_minus_one = []
    px = fmpz_poly([1])
    pm = fmpz_poly([1])
    for k in range(n + 1):
        if k:
            px *= fmpz_poly([n - k + 1, 1])
            pm *= fmpz_poly([n - k, 1])
        falling_x.append(px)
        falling_x_minus_one.append(pm)

    moments_x = []
    moments_x_minus_one = []
    for order in range(7):
        mx = fmpz_poly()
        mm = fmpz_poly()
        for k in range(n + 1):
            scalar = (-1) ** k * comb(n, k) ** 2 * k ** order
            mx += scalar * falling_x[k]
            mm += scalar * falling_x_minus_one[k]
        moments_x.append(mx)
        moments_x_minus_one.append(mm)

    answer = [fmpz_poly() for _ in range(5)]
    for permutation in permutations(range(4)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(4) for j in range(i + 1, 4))
        term = [fmpz_poly([(-1) ** inversions])]
        for i, j in enumerate(permutation):
            term = multiply_bivariate(
                term, [moments_x[i + j], moments_x_minus_one[i + j]])
        for j in range(5):
            answer[j] += term[j]
    return answer


def strictly_coefficient_positive(polynomial):
    return len(polynomial) > 0 and all(coefficient > 0
                                       for coefficient in polynomial)


def check_contiguity():
    for n in range(2, 12):
        for x in range(n, n + 8):
            for k in range(n + 1):
                lambda_x = (-1) ** k * comb(n, k) ** 2 * falling(x, k)
                lambda_previous = ((-1) ** k * comb(n, k) ** 2
                                   * falling(x - 1, k))
                ray_weight = lambda_x * (59 * x - 33 * k)
                assert ray_weight == 26 * x * lambda_x + 33 * x * lambda_previous


def check_mixed_cone_and_hurwitz():
    for n in range(4, 101):
        c0, c1, c2, c3, c4 = mixed_quartic_coefficients(n)
        assert all(strictly_coefficient_positive(p)
                   for p in (c0, c1, c2, c3, c4))

        delta2 = c3 * c2 - c4 * c1
        delta3 = c3 * c2 * c1 - c4 * c1 * c1 - c3 * c3 * c0
        assert strictly_coefficient_positive(delta2)
        assert strictly_coefficient_positive(delta3)

        assert all(p.degree() == 4 * n - 6 for p in (c0, c1, c2, c3, c4))
        assert delta2.degree() == 8 * n - 12
        assert delta3.degree() == 12 * n - 18


def check_nonreal_spectrum_certificate():
    n = x = 6
    moments_x = [sum((-1) ** k * comb(n, k) ** 2 * falling(x, k) * k ** j
                     for k in range(n + 1)) for j in range(7)]
    moments_previous = [
        sum((-1) ** k * comb(n, k) ** 2 * falling(x - 1, k) * k ** j
            for k in range(n + 1)) for j in range(7)]
    matrix_x = sp.Matrix(4, 4, lambda i, j: moments_x[i + j])
    matrix_previous = sp.Matrix(
        4, 4, lambda i, j: moments_previous[i + j])
    z = sp.symbols("z")
    polynomial = sp.Poly((matrix_previous + z * matrix_x).det(), z)
    primitive = sp.primitive(polynomial.as_expr(), z)[1]
    expected = (165158712 * z ** 4 + 264132846 * z ** 3
                + 155165249 * z ** 2 + 38907765 * z + 3729850)
    assert sp.expand(primitive - expected) == 0
    assert sp.Poly(primitive, z).count_roots(-sp.oo, sp.oo) == 0


def audit():
    check_contiguity()
    check_nonreal_spectrum_certificate()
    check_mixed_cone_and_hurwitz()


if __name__ == "__main__":
    audit()
    print("Note 1974 ray-contiguity/Hurwitz audit: PASS")
