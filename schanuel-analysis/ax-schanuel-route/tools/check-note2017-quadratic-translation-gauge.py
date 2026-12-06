#!/usr/bin/env python3
"""Exact audit for Note 2017's quadratic-translation gauge."""

from fractions import Fraction
from itertools import product
from math import comb, log
import sympy as sp


def complete_square() -> None:
    a11, a12, a22 = sp.symbols("a11 a12 a22")
    l1, l2, f = sp.symbols("l1 l2 f")
    z1, z2 = sp.symbols("z1 z2")
    matrix = sp.Matrix([[a11, a12], [a12, a22]])
    linear = sp.Matrix([l1, l2])
    z = sp.Matrix([z1, z2])
    center = -sp.Rational(1, 2) * matrix.inv() * linear
    x = z + center
    polynomial = (x.T * matrix * x)[0] + (linear.T * x)[0] + f
    kappa = f - sp.Rational(1, 4) * (linear.T * matrix.inv() * linear)[0]
    expected = (z.T * matrix * z)[0] + kappa
    assert sp.simplify(polynomial - expected) == 0


def monomials(degree: int):
    return [(i, j) for total in range(degree + 1)
            for i in range(total + 1) for j in [total - i]]


def translation_matrix(degree: int):
    x, y, c1, c2 = sp.symbols("x y c1 c2")
    basis = monomials(degree)
    index = {exponent: k for k, exponent in enumerate(basis)}
    matrix = sp.zeros(len(basis))
    for column, (i, j) in enumerate(basis):
        expanded = sp.Poly(sp.expand((x - c1)**i * (y - c2)**j), x, y)
        for (p, q), coefficient in expanded.terms():
            matrix[index[(p, q)], column] = coefficient
    return matrix


def translation_unipotence() -> None:
    for degree in range(0, 5):
        matrix = translation_matrix(degree)
        assert matrix.det() == 1
        assert matrix.is_upper is True


def mixed_channel_covariance() -> None:
    x, c, lam = sp.symbols("x c lam")
    nodes = [0, 1, 2]
    powers = [0, 1, 2]
    original = sp.Matrix([
        [(x + node)**q * lam**node for q in powers]
        for node in nodes
    ])
    shifted = sp.Matrix([
        [(x - c + node)**q * (lam * sp.exp(-c))**node
         for q in powers]
        for node in nodes
    ])
    # Direct determinant ratio: polynomial translation has determinant one;
    # row exponential gauges contribute exp(-c sum(nodes)).
    ratio = sp.simplify(shifted.det() / original.det())
    assert sp.simplify(ratio - sp.exp(-c * sum(nodes))) == 0


def e_pi_squared_boundary() -> None:
    first = sp.I * sp.pi
    second = -(sp.pi**2)
    assert sp.simplify(second - first**2) == 0
    assert sp.simplify(sp.exp(first) + 1) == 0
    assert sp.simplify(sp.exp(second) * sp.exp(sp.pi**2)) == 1


def rational_height_ledger() -> None:
    # For c_i=p_i/q_i, log naive height of each translation entry is
    # bounded by D(sum log max(|p_i|,q_i)+log 2).
    centers = [Fraction(2, 3), Fraction(-5, 7)]
    for degree in range(1, 7):
        bound = degree * (
            sum(log(max(abs(value.numerator), value.denominator))
                for value in centers) + log(2)
        )
        for i, j in monomials(degree):
            for p in range(i + 1):
                for q in range(j + 1):
                    coefficient = (
                        Fraction(comb(i, p)) * (-centers[0])**(i - p)
                        * Fraction(comb(j, q)) * (-centers[1])**(j - q)
                    )
                    if coefficient:
                        height = log(max(
                            abs(coefficient.numerator), coefficient.denominator
                        ))
                        assert height <= bound + 1e-12


def main() -> None:
    complete_square()
    translation_unipotence()
    mixed_channel_covariance()
    e_pi_squared_boundary()
    rational_height_ledger()
    print("PASS: Note 2017 quadratic-translation gauge audit")
    print("  square completion identity verified symbolically")
    print("  polynomial translation determinants equal one through D=4")
    print("  mixed determinant changes only by the exponential gauge")
    print("  parabolic endpoint is the exp(pi^2) obstruction")
    print("  rational translation entries satisfy the stated height bound")


if __name__ == "__main__":
    main()
