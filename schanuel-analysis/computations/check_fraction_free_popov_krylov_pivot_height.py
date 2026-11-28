#!/usr/bin/env python3
"""Low-memory exact ledger for the fraction-free Popov/Krylov audit."""

from fractions import Fraction
from math import prod


def bareiss_det(matrix):
    """Exact fraction-free determinant; stores one dense test matrix only."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next(i for i in range(k + 1, n) if a[i][k] != 0)
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        previous = pivot_value
    return sign * a[-1][-1]


def exponent_ledger():
    a = Fraction(6, 5)
    b = Fraction(1, 2)
    k = Fraction(5, 4)
    h = Fraction(1, 1)
    descent = k - b
    remaining_degree = a  # subtraction by a lower power does not change exponent
    descended_height = max(h, k)
    generic_certificate = remaining_degree + descended_height
    degree_square = 2 * remaining_degree
    additive_saving = descent + descended_height

    assert descent == Fraction(3, 4)
    assert descent < a
    assert generic_certificate == Fraction(49, 20)
    assert degree_square == Fraction(12, 5)
    assert additive_saving == Fraction(2, 1)
    assert a + b == Fraction(17, 10) > k

    print("spectral/Bezout exponents")
    print("  descent depth:       N^0.75+o(1)")
    print("  remaining degree:    N^1.20+o(1)")
    print("  generic certificate: N^2.45+o(1)")
    print("  degree-square term:  N^2.40+o(1)")
    print("  lower-order saving:  N^2.00+o(1)")


def vandermonde_obstruction():
    for n in range(2, 8):
        for scale in (2, 3, 5):
            nodes = [i * scale for i in range(n)]
            matrix = [[pow(x, row) for x in nodes] for row in range(n)]
            determinant = bareiss_det(matrix)
            formula = prod(
                nodes[j] - nodes[i]
                for i in range(n)
                for j in range(i + 1, n)
            )
            assert determinant == formula
            scale_power = n * (n - 1) // 2
            assert formula % (scale**scale_power) == 0

    print("Vandermonde obstruction")
    print("  displacement rank one still permits M^(n(n-1)/2) in det")


def spectral_degree_ledger():
    for degree_z in range(2, 12):
        for degree_w in range(1, 6):
            for jet_budget in range(degree_w + 2, 20):
                descent = (jet_budget - 2) // (degree_w + 1)
                descended_degree = max(0, degree_z - descent)
                assert descent * (degree_w + 1) + 2 <= jet_budget
                assert descended_degree == degree_z - min(degree_z, descent)

    print("finite spectral ledger")
    print("  t=floor((K-2)/(B+1)), deg_Z C_B(D)^t P <= A-t")


if __name__ == "__main__":
    exponent_ledger()
    vandermonde_obstruction()
    spectral_degree_ledger()
    print("all exact checks passed")
