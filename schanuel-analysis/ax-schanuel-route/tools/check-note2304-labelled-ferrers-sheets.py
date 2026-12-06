#!/usr/bin/env python3
"""Exact audits for Note 2304's labelled Ferrers-sheet determinant."""

from fractions import Fraction

import mpmath as mp
import sympy as sp

mp.mp.dps = 80
c = sp.symbols("c")


def rational_power_integral(left, right, exponent):
    assert exponent != 0
    return (right**exponent-left**exponent)/exponent


def sheet_moment(rectangle, exponent):
    a, b, d, e = rectangle
    if exponent == 0:
        return None
    return (rational_power_integral(a, b, exponent)
            * rational_power_integral(d, e, exponent))


def real_sheet_mass(rectangle):
    a, b, d, e = rectangle
    return mp.log(mp.mpf(b.numerator)*a.denominator
                  /(mp.mpf(b.denominator)*a.numerator)) \
        * mp.log(mp.mpf(e.numerator)*d.denominator
                 /(mp.mpf(e.denominator)*d.numerator))


# A rational 2 by 2 partition of [1/2,1] x [1/3,1].
t_intervals = [(Fraction(1, 2), Fraction(2, 3)),
               (Fraction(2, 3), Fraction(1, 1))]
u_intervals = [(Fraction(1, 3), Fraction(1, 2)),
               (Fraction(1, 2), Fraction(1, 1))]
rectangles = [(a, b, d, e) for a, b in t_intervals for d, e in u_intervals]
assert mp.almosteq(sum(map(real_sheet_mass, rectangles)),
                   mp.log(2)*mp.log(3))


for local_size in (1, 2, 3):
    row_exponents = list(range(1, local_size+1))
    column_exponents = list(range(local_size+1, 2*local_size+1))
    total_size = 1 + len(rectangles)*local_size
    matrix = sp.zeros(total_size)
    matrix[0, 0] = c
    offset = 1
    core_determinants = []
    for rectangle in rectangles:
        core = sp.zeros(local_size)
        for i, a in enumerate(row_exponents):
            matrix[offset+i, 0] = sp.Rational(sheet_moment(rectangle, a))
            for j, b in enumerate(column_exponents):
                matrix[0, offset+j] = sp.Rational(sheet_moment(rectangle, -b))
                value = sp.Rational(sheet_moment(rectangle, a-b))
                matrix[offset+i, offset+j] = value
                core[i, j] = value
        assert core.det() != 0
        core_determinants.append(core.det())
        offset += local_size

    determinant = sp.Poly(sp.factor(matrix.det()), c)
    assert determinant.degree() == 1
    assert determinant.coeff_monomial(c) == sp.prod(core_determinants)

    # Substitute the actual four masses separately in the determinant
    # decomposition.  All generalized Andreief summands have one sign.
    summands = []
    offset = 1
    for sheet_index, rectangle in enumerate(rectangles):
        indices = list(range(offset, offset+local_size))
        bordered = sp.zeros(local_size+1)
        bordered[0, 0] = sp.Float(real_sheet_mass(rectangle), 70)
        for i in range(local_size):
            bordered[i+1, 0] = matrix[indices[i], 0]
            bordered[0, i+1] = matrix[0, indices[i]]
            for j in range(local_size):
                bordered[i+1, j+1] = matrix[indices[i], indices[j]]
        other = sp.prod(core_determinants[j]
                        for j in range(len(rectangles)) if j != sheet_index)
        summands.append(sp.N(bordered.det()*other, 60))
        offset += local_size
    signs = [sp.sign(value) for value in summands]
    assert all(sign == signs[0] and sign != 0 for sign in signs)
    assert sum(summands) != 0

print("note2304 labelled-sheet rationality, affine coefficient, and sign verified")
