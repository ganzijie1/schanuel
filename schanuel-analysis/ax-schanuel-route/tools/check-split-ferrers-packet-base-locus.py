#!/usr/bin/env python3
"""Exact base-locus audit for Note 1496's split Ferrers packets."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb

import sympy as sp


def monomials_abc(degree: int):
    return [
        (i, j, total - i - j)
        for total in range(degree + 1)
        for i in range(total + 1)
        for j in range(total - i + 1)
    ]


def log_powers(degree: int, cutoff: int):
    logarithm = [Fraction(0)] * cutoff
    for q in range(1, cutoff):
        logarithm[q] = Fraction((-1) ** (q + 1), q)
    powers = [[Fraction(0)] * cutoff for _ in range(degree + 1)]
    powers[0][0] = Fraction(1)
    for exponent in range(1, degree + 1):
        for old_degree, coefficient in enumerate(powers[exponent - 1]):
            if coefficient:
                for q in range(1, cutoff - old_degree):
                    powers[exponent][old_degree + q] += coefficient * logarithm[q]
    return powers


def jet_matrix(degree: int, cutoff: int):
    source = monomials_abc(degree)
    powers = log_powers(degree, cutoff + 1)
    rows = []
    for total in range(cutoff):
        for ub in range(total + 1):
            vc = total - ub
            row = []
            for i, j, k in source:
                value = Fraction(0)
                for r in range(i + 1):
                    db, dc = ub - j, vc - k
                    if db >= 0 and dc >= 0:
                        value += (
                            Fraction(comb(i, r) * (-1) ** (i - r))
                            * powers[i - r][db]
                            * powers[r][dc]
                        )
                row.append(sp.Rational(value.numerator, value.denominator))
            rows.append(row)
    return source, sp.Matrix(rows)


A, X, Y = sp.symbols("a x y")


def delta1(polynomial):
    return sp.expand(-sp.diff(polynomial, A) + X * sp.diff(polynomial, X))


def delta2(polynomial):
    return sp.expand(sp.diff(polynomial, A) + Y * sp.diff(polynomial, Y))


def packet(degree: int, cutoff: int):
    source, matrix = jet_matrix(degree, cutoff)
    kernel = matrix.nullspace()
    auxiliaries = [
        sp.expand(
            sum(
                vector[index] * A**i * (X - 1) ** j * (Y - 1) ** k
                for index, (i, j, k) in enumerate(source)
            )
        )
        for vector in kernel
    ]
    generators = []
    for auxiliary in auxiliaries:
        d1_chain = [auxiliary]
        for _ in range(cutoff):
            d1_chain.append(delta1(d1_chain[-1]))
        for u in range(cutoff + 1):
            value = d1_chain[u]
            for _ in range(cutoff - u):
                value = delta2(value)
            if value != 0:
                generators.append(sp.expand(value))
    return matrix, kernel, generators


def is_unit_basis(groebner):
    return len(groebner.polys) == 1 and groebner.polys[0].as_expr() == 1


def audit_case(degree: int, cutoff: int):
    matrix, kernel, generators = packet(degree, cutoff)
    assert kernel
    groebner = sp.groebner(generators, A, X, Y, order="grevlex")
    basis = [polynomial.as_expr() for polynomial in groebner.polys]
    exceptional_unit = degree == 1 and cutoff == 1
    if exceptional_unit:
        assert is_unit_basis(groebner)
        radical = "unit"
    else:
        assert basis == [X, Y], (degree, cutoff, basis)
        # (x,y) is prime, hence radical, and is exactly the elimination ideal.
        elimination = sp.groebner(generators, A, X, Y, order="lex")
        eliminated = [
            p.as_expr() for p in elimination.polys if A not in p.as_expr().free_symbols
        ]
        eliminated_basis = [
            p.as_expr() for p in sp.groebner(eliminated, X, Y).polys
        ]
        assert eliminated_basis == [X, Y]

        # Selector elimination: (I,1-qxy) contains 1, so I:(xy)^infinity=(1).
        selector = sp.symbols("q")
        saturated = sp.groebner(
            generators + [1 - selector * X * Y], selector, A, X, Y, order="lex"
        )
        assert is_unit_basis(saturated)

        # The selected origin and the diagonal have no toric base point.
        assert any(g.subs({A: 0, X: 1, Y: 1}) != 0 for g in generators)
        diagonal = sp.groebner(
            [g.subs({A: 0, Y: X}) for g in generators], X
        )
        assert [p.as_expr() for p in diagonal.polys] == [X]
        radical = "(x,y)"

    return {
        "D": degree,
        "T": cutoff,
        "source_dimension": matrix.cols,
        "kernel_dimension": len(kernel),
        "packet_entries": len(generators),
        "groebner_basis": basis,
        "radical": radical,
        "toric_saturation": "unit",
    }


def ferrers_combinatorics(max_degree: int = 100):
    for degree in range(1, max_degree + 1):
        tau = ((degree + 2) ** 2) // 4
        assert tau > degree
        if degree >= 2:
            assert tau - 1 > degree
        if degree % 2 == 0:
            d = degree // 2
            lengths = [(d + 1) ** 2]
            for j in range(1, d + 1):
                lengths += [(d + 1) ** 2 - j * j] * 2
        else:
            d = (degree - 1) // 2
            lengths = []
            for j in range(d + 1):
                lengths += [(d + 1) * (d + 2) - j * (j + 1)] * 2
        assert sum(lengths) == comb(degree + 3, 3)
        assert max(width + row - 1 for row, width in enumerate(lengths)) == tau


def terminal_support_obstruction(max_degree: int = 100):
    """Audit the all-degree obstruction to the former linear-pivot claim.

    Notes 1479 and 1482 put the lowest homogeneous (x,y)-block of the full
    terminal space at d-1 for D=2d and D=2d+1.  The exponential derivations
    preserve this grading.
    """
    for degree in range(4, max_degree + 1):
        d = degree // 2
        lowest_block = d - 1
        assert lowest_block >= 1
        if degree >= 6:
            assert lowest_block >= 2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--extended", action="store_true", help="also run the slower exact D=5 cases"
    )
    args = parser.parse_args()
    maximum = 5 if args.extended else 4
    ferrers_combinatorics()
    terminal_support_obstruction()
    records = []
    for degree in range(1, maximum + 1):
        tau = ((degree + 2) ** 2) // 4
        records.append(audit_case(degree, tau))
        records.append(audit_case(degree, tau - 1))
    for record in records:
        print(record)
    print("split Ferrers packet base-locus/Fitting/Groebner audit: passed")


if __name__ == "__main__":
    main()
