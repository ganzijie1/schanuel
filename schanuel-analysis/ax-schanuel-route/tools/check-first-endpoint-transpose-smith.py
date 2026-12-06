#!/usr/bin/env python3
"""Exact transpose/Smith certificate for the first endpoint jump.

The positive depth <= 3 fan has eight column families.  After putting
T=exp(xy)-1 and w=1/y, and removing the common unit
y^L(1+x)^L, their first eight w-coefficients form one fixed matrix over
Q[[T]].  This script proves its local Smith profile, computes the universal
five-jet boundary state, and certifies a boundary minor which is independent
of L.  Small degrees L=2,3 are checked directly over Z.
"""

from __future__ import annotations

import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import QQ


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "transpose_coupled")
NEWTON = COUPLED.NEWTON

TYPES = (
    (0, 0, 0), (0, 0, 1), (1, 0, 0), (1, 0, 1),
    (1, 1, 0), (2, 0, 0), (2, 1, 0), (3, 0, 0),
)


def fixed_w_matrix():
    """Return [w^0,...,w^7] of the eight normalized generators."""
    t, w = sp.symbols("t w")
    columns = []
    for a, r, v in TYPES:
        generator = (t**r * w**(a + r) * (2 + t*w)**r
                     * (1 + t*w)**(-a) * (sp.exp(t*w**2) - 1)**v)
        jet = sp.series(generator, w, 0, 8).removeO().expand()
        columns.append([sp.factor(jet.coeff(w, d)) for d in range(8)])
    return t, sp.Matrix(8, 8, lambda d, j: columns[j][d])


def local_smith_certificate():
    t, matrix = fixed_w_matrix()
    determinant = sp.factor(matrix.det())
    assert determinant == t**12 * (3*t - 1)**2 / 36

    domain = QQ.poly_ring(t)
    smith = smith_normal_form(matrix, domain=domain)
    diagonal = [sp.factor(smith[i, i]) for i in range(8)]
    valuations = []
    for value in diagonal:
        polynomial = sp.Poly(value, t)
        valuations.append(min(monomial[0] for monomial, _ in polynomial.terms()))
    assert valuations == [0, 0, 0, 0, 2, 2, 3, 5]
    return t, matrix, determinant, valuations


def high_deficit_certificate(t, matrix):
    """Rows d>=8 needed before q=B+2 are integral old-row combinations."""
    w = sp.symbols("w")
    extended = []
    for a, r, v in TYPES:
        generator = (t**r * w**(a + r) * (2 + t*w)**r
                     * (1 + t*w)**(-a) * (sp.exp(t*w**2) - 1)**v)
        jet = sp.series(generator, w, 0, 20).removeO().expand()
        extended.append([jet.coeff(w, d) for d in range(20)])
    inverse = matrix.inv()
    reports = {}
    for d in range(8, 20):
        row = sp.Matrix(1, 8, lambda _i, j: extended[j][d])
        coefficients = [sp.factor(value) for value in list(row * inverse)]
        # At the first jump the omitted d=0,1 rows must not re-enter through
        # a high-deficit recurrence.  In fact d=2 is absent as well.
        assert coefficients[:3] == [0, 0, 0]
        valuations = []
        for value in coefficients[3:]:
            numerator, denominator = map(sp.Poly, sp.fraction(value), (t, t))
            assert denominator.eval(0) != 0
            if numerator.is_zero:
                valuations.append(10**9)
            else:
                valuations.append(min(monomial[0]
                                      for monomial, _ in numerator.terms()))
        lower_bound = (d - 6) // 2
        assert min(valuations) >= lower_bound
        reports[d] = min(valuations)
    return reports


def coefficient_jets(matrix, t, maximum: int):
    """Substitute t=log(1+T), the actual Newton uniformizer."""
    T = sp.symbols("T")
    log = sp.log(1 + T)
    jets = [[sp.series(matrix[d, j].subs(t, log), T, 0, maximum + 1)
             .removeO().expand()
             for j in range(8)] for d in range(8)]
    return T, jets


def toeplitz_row(jets, T, degree: int, deficit: int, block: int):
    row = sp.zeros(1, 8 * block)
    for u in range(block):
        if u > degree:
            continue
        for family in range(8):
            row[0, 8*u + family] = jets[deficit][family].coeff(T, degree-u)
    return row


def universal_boundary_certificate(matrix, t):
    """Compute the B=5 state forced by the largest Smith exponent 5."""
    B = 5
    T, jets = coefficient_jets(matrix, t, B + 1)
    lower = sp.Matrix.vstack(*[
        toeplitz_row(jets, T, q, d, B)
        for q in range(B) for d in range(8)
    ])
    assert lower.rank() == 8*B - 12
    kernel = sp.Matrix.hstack(*lower.nullspace())
    assert kernel.shape == (8*B, 12)

    ell = sp.symbols("ell")
    old_boundary = [toeplitz_row(jets, T, B, d, B) for d in range(2, 8)]
    # Multiplying back by (1+t w)^L changes the outer endpoint d=2 by
    # L times the omitted (B,d=1) coefficient.  All other correction terms
    # are earlier rows or one of the six old boundary constraints.
    outer = (toeplitz_row(jets, T, B + 1, 2, B)
             + ell * toeplitz_row(jets, T, B, 1, B))
    inner = toeplitz_row(jets, T, B + 1, 3, B)
    boundary = sp.Matrix.vstack(*old_boundary, outer, inner) * kernel
    assert boundary[:6, :].rank() == 6
    assert boundary.rank() == 8

    # This is an exact, basis-dependent certificate for the basis returned
    # by SymPy's rational nullspace.  Its important feature is that ell drops
    # out, so it proves nonvanishing for every L, not merely generic L.
    minor = sp.factor(boundary[:, :8].det())
    assert minor == sp.Rational(-13, 2640)
    return {
        "lower_rank": lower.rank(),
        "kernel_dimension": kernel.cols,
        "old_boundary_rank": boundary[:6, :].rank(),
        "augmented_boundary_rank": boundary.rank(),
        "uniform_minor": minor,
    }


def direct_small_degree(L: int):
    """Exact Z-rank guard for the two degrees before support separation."""
    _Q, labels, columns = COUPLED.data(L)
    B = 2*L + 1
    rows = [(q, n) for q, n in labels if q <= B]
    endpoints = [
        (B + 1, -3*L), (B + 1, -3*L + 1),
        (B + 1, 3*L - 1), (B + 1, 3*L),
    ]
    columns = [column for column in columns if COUPLED.valuation(column) <= B]
    stirling = NEWTON.stirling2_table(B + 1)
    matrix = fmpz_mat(len(rows) + 4, len(columns))
    for row, (q, n) in enumerate(rows + endpoints):
        for col, column in enumerate(columns):
            value = NEWTON.scaled_entry(q, n, column, stirling)
            if value:
                matrix[row, col] = value
    old_matrix = fmpz_mat(len(rows), len(columns))
    for row in range(len(rows)):
        for col in range(len(columns)):
            if matrix[row, col]:
                old_matrix[row, col] = matrix[row, col]
    old_rank = old_matrix.rank()
    augmented_rank = matrix.rank()
    assert old_rank == len(rows)
    assert augmented_rank == old_rank + 4
    return old_rank, augmented_rank


def family_audit(L: int):
    """Check that depth <=3 is exactly TYPES x {0,...,B-1}."""
    _Q, _labels, columns = COUPLED.data(L)
    B = 2*L + 1
    old = [column for column in columns if COUPLED.valuation(column) <= B]
    fan = []
    for i, j, u, v in old:
        e, r = i-j, min(i, j)
        depth = L-e+r+2*v
        if depth <= 3:
            fan.append((L-e, r, v, u))
    expected = [(a, r, v, u) for u in range(B) for a, r, v in TYPES]
    assert sorted(fan) == sorted(expected)

    # At q*=2L+2 these columns cannot reach the reflected endpoints once
    # L>=4: n >= e-q*+r >= -L-5 > -3L+1.
    if L >= 4:
        qstar = B + 1
        stirling = NEWTON.stirling2_table(qstar)
        for i, j, u, v in old:
            e, r = i-j, min(i, j)
            if L-e+r+2*v <= 3:
                assert NEWTON.scaled_entry(qstar, -3*L, (i, j, u, v), stirling) == 0
                assert NEWTON.scaled_entry(qstar, -3*L + 1, (i, j, u, v), stirling) == 0
    return len(fan)


if __name__ == "__main__":
    t, matrix, determinant, valuations = local_smith_certificate()
    high_rows = high_deficit_certificate(t, matrix)
    boundary = universal_boundary_certificate(matrix, t)
    fans = {L: family_audit(L) for L in range(2, 9)}
    small = {L: direct_small_degree(L) for L in (2, 3)}
    print({
        "det_G": determinant,
        "local_smith_valuations": valuations,
        "high_deficit_min_valuations": high_rows,
        "universal_boundary": boundary,
        "fan_sizes": fans,
        "small_exact_ranks": small,
    })
    print("PASS: the first four endpoint rows have rank four for every L>=2")
