#!/usr/bin/env python3
"""Exact fixed-field norm bookkeeping for a triangular simple-zero toy."""

from fractions import Fraction


def mul(x, y):
    a, b = x; c, d = y
    return (a*c+2*b*d, a*d+b*c)


def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])


def det2(a, b, c, d):
    return sub(mul(a, d), mul(b, c))


def main():
    one = (Fraction(1), Fraction(0))
    zero = (Fraction(0), Fraction(0))
    lower = (Fraction(0), Fraction(1, 2))
    diagonal = (Fraction(1), Fraction(1, 3))
    Jdet = det2(one, zero, lower, diagonal)
    D, M, degree = 6, 2, 2
    cleared = (Jdet[0]*D**M, Jdet[1]*D**M)
    norm_cleared = cleared[0]**2-2*cleared[1]**2
    norm_det = Jdet[0]**2-2*Jdet[1]**2
    threshold = Fraction(1, D**(degree*M))
    assert Jdet == diagonal
    assert cleared == (Fraction(36), Fraction(12))
    assert norm_cleared == 1008
    assert norm_det == Fraction(7, 9)
    print({"field": "Q(sqrt(2))", "m": degree, "D": D, "M": M,
           "jacobian_determinant": Jdet,
           "cleared_integral": cleared,
           "norm_cleared": norm_cleared,
           "absolute_norm_determinant": abs(norm_det),
           "all_conjugate_threshold": threshold,
           "strict_saving": abs(norm_det) < threshold})


if __name__ == "__main__":
    main()
