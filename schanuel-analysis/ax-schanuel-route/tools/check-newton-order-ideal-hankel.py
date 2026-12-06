#!/usr/bin/env python3
"""Audit Newton order-ideal minors and reciprocal-factorial Hankel blocks."""

from __future__ import annotations

from math import factorial

import sympy as sp
from sympy.functions.combinatorial.numbers import stirling


def newton_matrices(size: int):
    # Input: T^u=(exp(t)-1)^u, expressed in the t basis.
    source = sp.Matrix(size, size, lambda m, u:
                       (sp.Rational(factorial(u)
                                    * stirling(m, u, kind=2), factorial(m))
                        if m >= u else 0))
    # Output: t^q=log(1+T)^q, expressed in the T basis.
    output = sp.Matrix(size, size, lambda m, q:
                       (sp.Rational(factorial(q)
                                    * stirling(m, q, kind=1, signed=True),
                                    factorial(m))
                        if m >= q else 0))
    assert output*source == sp.eye(size)
    return output, source


def order_ideal_minor_audit(size: int = 6):
    output, source = newton_matrices(size)
    matrix = sp.Matrix(size, size,
                       lambda i, j: sp.Rational((i+2)*(j+3)+i*j, i+j+1))
    transformed = output*matrix*source

    # A lower output prefix and an upper input suffix are closed under the
    # two triangular Newton actions.
    width = size//2
    rows = list(range(width))
    columns = list(range(size-width, size))
    assert transformed.extract(rows, columns).det() == \
        matrix.extract(rows, columns).det()

    # A non-upper input set is not protected.  This is a concrete witness,
    # rather than a claim that every nonideal minor must change.
    bad_columns = list(range(width))
    assert transformed.extract(rows, bad_columns).det() != \
        matrix.extract(rows, bad_columns).det()


def common_ratio_audit():
    t, w = sp.symbols("t w")
    x = t*w
    y = t*w**2
    ratio = ((1+x)**2*(sp.exp(y)-1)/y)
    z = w/(1+x)
    # This is (t^-1 B_d)/A_d and is independent of d.
    for d in range(2, 9):
        a_column = z**d
        b_column = z**(d-2)*(sp.exp(y)-1)
        assert sp.simplify((b_column/t)/a_column-ratio) == 0
    assert sp.expand(sp.series((sp.exp(y)-1)/y, t, 0, 5).removeO()) == \
        sum(t**j*w**(2*j)/factorial(j+1) for j in range(5))


def hankel_formula(size: int, shift: int):
    matrix = sp.Matrix(size, size, lambda i, j:
                       sp.Rational(1, factorial(shift+i+j)))
    expected = (sp.Rational(
        (-1)**(size*(size-1)//2)
        * sp.prod(factorial(j) for j in range(size)),
        sp.prod(factorial(shift+size-1+i) for i in range(size))))
    assert matrix.det(method="domain-ge") == expected
    return expected


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=7)
    args = parser.parse_args()
    order_ideal_minor_audit(max(4, args.size))
    common_ratio_audit()
    for m in range(1, args.size+1):
        for shift in range(4):
            assert hankel_formula(m, shift) != 0
    print("PASS: Newton preserves the declared order-ideal minors, the "
          "common ratio splits, and every shifted reciprocal-factorial "
          "Hankel determinant has the closed nonzero product")
