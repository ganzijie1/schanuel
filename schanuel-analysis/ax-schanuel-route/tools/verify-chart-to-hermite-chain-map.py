#!/usr/bin/env python3
"""Exact Note-56 chart cycles in the actual centered Hermite row complex."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import factorial, gcd
from pathlib import Path
from functools import reduce
import sympy as sp


path = Path(__file__).with_name("analyze-logproduct-anchor-base-locus.py")
spec = spec_from_file_location("centered_rows", path)
module = module_from_spec(spec)
spec.loader.exec_module(module)


def as_fraction(value):
    return Fraction(int(value.p), int(value.q))


def primitive(vector):
    integers = [int(x) for x in vector]
    common = reduce(gcd, (abs(x) for x in integers if x), 0)
    integers = [x // common for x in integers]
    first = next(x for x in integers if x)
    if first < 0:
        integers = [-x for x in integers]
    return integers


def chart_matrix(L):
    B = 2 * L + 1
    basis, labels, rows = module.rational_matrix(L, B + 1)
    index = {label: position for position, label in enumerate(labels)}
    x = sp.symbols("x")
    annihilator = sp.Poly(sp.prod(x - v for v in range(B)), x)
    d = [int(annihilator.coeff_monomial(x**m)) for m in range(B + 1)]

    columns = []
    names = []
    for side, side_name in ((-1, "lower"), (1, "upper")):
        first = [0] * len(labels)
        second = [0] * len(labels)
        for m, coefficient in enumerate(d):
            if not coefficient:
                continue
            weight = coefficient * factorial(m)
            first[index[(m, side * (L + m))]] += weight
            second[index[(m, side * (L + m - 1))]] += weight
            if m:
                second[index[(m - 1, side * (L + m - 1))]] -= L * weight
        columns.extend((primitive(first), primitive(second)))
        names.extend((f"{side_name}:D_B H_0", f"{side_name}:D_B(H_1-LzH_0)"))

    kappa = sp.Matrix(len(labels), 4, lambda i, j: columns[j][i])
    differential = sp.Matrix(
        rows.ncols(),
        rows.nrows(),
        lambda i, j: sp.Rational(int(rows[j, i].p), int(rows[j, i].q)),
    )
    assert differential * kappa == sp.zeros(len(basis), 4)
    assert kappa.rank() == 4

    # Angular reflection exchanges the lower and upper columns exactly.
    reflection = sp.zeros(len(labels), len(labels))
    for j, (order, exponent) in enumerate(labels):
        reflection[index[(order, -exponent)], j] = 1
    assert reflection * kappa[:, 0] == kappa[:, 2]
    assert reflection * kappa[:, 1] == kappa[:, 3]
    return basis, labels, differential, kappa, names


for L in (1, 2, 3):
    basis, labels, differential, kappa, names = chart_matrix(L)
    print(f"L={L} d_H_shape={differential.shape} kappa_shape={kappa.shape}")
    for column, name in enumerate(names):
        support = [
            (labels[row], int(kappa[row, column]))
            for row in range(len(labels))
            if kappa[row, column]
        ]
        print(f"  {name}: {support}")
    height = max(abs(int(entry)) for entry in kappa)
    print(f"  rank(kappa)=4 max_abs_entry={height}")

print("PASS: d_H kappa_L=kappa_L d_chart=0 for L=1,2,3 over Q.")
