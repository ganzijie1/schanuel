#!/usr/bin/env python3
"""Exact boundary certificate for the second clean positive endpoint jump."""

from __future__ import annotations

import importlib.util
from math import comb, gcd
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat, fmpz_mat, nmod_mat

HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "second_boundary")
NEWTON = COUPLED.NEWTON
D, R, B = 5, 18, 11
ALL_TYPES = tuple((a, r, v) for a in range(6) for r in range(a+1)
                  for v in range((D-a-r)//2+1))
# The two omitted generators have unit-pivot relations proved by the companion
# Smith checker, so this is a saturated chart of the full twenty-column module.
TYPES = tuple(kind for kind in ALL_TYPES
              if kind not in ((1, 1, 0), (2, 1, 0)))
assert len(TYPES) == 18


def normalized_jets():
    t, w, T = sp.symbols("t w T")
    maximum = B+2
    jets = [[[sp.Rational(0) for _q in range(maximum+1)]
             for _kind in TYPES] for _d in range(R)]
    for j, (a, r, v) in enumerate(TYPES):
        value = (t**r*w**(a+r)*(2+t*w)**r*(1+t*w)**(-a)
                 *(sp.exp(t*w**2)-1)**v)
        expansion = sp.series(value, w, 0, R).removeO().expand()
        for d in range(R):
            series = sp.series(expansion.coeff(w, d).subs(t, sp.log(1+T)),
                               T, 0, maximum+1).removeO().expand()
            for q in range(maximum+1):
                jets[d][j][q] = series.coeff(T, q)
    logs = []
    for k in range(R):
        series = sp.series(sp.log(1+T)**k, T, 0, maximum+1).removeO().expand()
        logs.append([series.coeff(T, q) for q in range(maximum+1)])
    return jets, logs


def normalized_row(jets, degree, deficit):
    row = [sp.Rational(0)]*(len(TYPES)*B)
    for u in range(min(B-1, degree)+1):
        for j in range(len(TYPES)):
            row[u*len(TYPES)+j] = jets[deficit][j][degree-u]
    return row


def actual_row(jets, logs, ell, degree, deficit):
    """Restore the removed unit (1+t w)^ell exactly."""
    row = [sp.Rational(0)]*(len(TYPES)*B)
    for u in range(min(B-1, degree)+1):
        q = degree-u
        for j in range(len(TYPES)):
            value = 0
            for k in range(deficit+1):
                for h in range(q+1):
                    value += (sp.binomial(ell, k)*logs[k][h]
                              *jets[deficit-k][j][q-h])
            row[u*len(TYPES)+j] = sp.expand_func(value)
    return row


def as_fmpq(value):
    return fmpq(int(value.p), int(value.q))


def rational_matrix(rows):
    matrix = fmpq_mat(len(rows), len(rows[0]))
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                matrix[i, j] = as_fmpq(value)
    return matrix


def kernel_from_rref(rows):
    reduced, rank = rational_matrix(rows).rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(reduced.ncols()) if reduced[i, j]))
    pivot_set = set(pivots)
    free = [j for j in range(reduced.ncols()) if j not in pivot_set]
    kernel = [[sp.Rational(0) for _ in free]
              for _ in range(reduced.ncols())]
    for c, free_column in enumerate(free):
        kernel[free_column][c] = 1
        for i, pivot in enumerate(pivots):
            value = reduced[i, free_column]
            kernel[pivot][c] = -sp.Rational(int(value.numerator),
                                            int(value.denominator))
    return rank, kernel


def boundary_certificate():
    jets, logs = normalized_jets()
    # All lower pages, followed by the old q=B endpoint boundary.  Unit
    # multiplication is triangular here, hence normalized rows are equivalent.
    lower = [normalized_row(jets, q, d) for q in range(B) for d in range(R)]
    base = lower+[normalized_row(jets, B, d) for d in range(2, R)]
    assert rational_matrix(lower).rank() == 128
    base_rank, kernel = kernel_from_rref(base)
    assert base_rank == 144 and len(kernel[0]) == 54

    ell = sp.symbols("ell")
    # Every old row on q=B+1 is present, not only its two endpoint pivots.
    # Checking d=2,...,17 is the finite jet part of that assertion; the
    # high-deficit closure is audited separately in the companion checker.
    old_next = [actual_row(jets, logs, ell, B+1, d)
                for d in range(2, R)]
    current = [actual_row(jets, logs, ell, B+2, d)
               for d in range(2, 6)]
    rows = old_next + current
    quotient = sp.Matrix([[sp.factor(sum(row[i]*kernel[i][j]
                                          for i in range(len(row))))
                           for j in range(len(kernel[0]))] for row in rows])
    # This 20x20 minor includes every one of the sixteen old rows and all four
    # current rows.  It is constant and nonzero, hence has no exceptional L.
    columns = tuple(range(18))+(22, 24)
    minor = sp.factor(quotient[:, columns].det())
    expected = sp.Rational(
        1687485654277588083732497,
        327005215081298928609734701620581959525308825600000000)
    assert sp.factor(minor-expected) == 0, (minor, expected)
    return base_rank, 160, 164, columns, minor


def direct_small_degree(L):
    """Close L=2,3,4 before the universal B>=11 shift applies."""
    _Q, labels, columns = COUPLED.data(L)
    boundary = 2*L+1
    old_rows = [row for row in labels if row[0] <= boundary+1]
    new_rows = [(boundary+2, n) for n in range(3*L-2, 3*L+2)]
    columns = [column for column in columns
               if COUPLED.valuation(column) <= boundary+1]
    stirling = NEWTON.stirling2_table(boundary+2)
    matrix = fmpz_mat(len(old_rows)+4, len(columns))
    for i, row in enumerate(old_rows+new_rows):
        for j, column in enumerate(columns):
            value = NEWTON.scaled_entry(row[0], row[1], column, stirling)
            if value:
                matrix[i, j] = value
    old = fmpz_mat(len(old_rows), len(columns))
    for i in range(len(old_rows)):
        for j in range(len(columns)):
            old[i, j] = matrix[i, j]
    old_rank, augmented_rank = old.rank(), matrix.rank()
    assert old_rank == len(old_rows)
    assert augmented_rank == old_rank+4
    return old_rank, augmented_rank


def direct_four_endpoint_degree(L, prime=1_000_003):
    """Audit the coupled positive/negative jump; modular full rank is exact."""
    _Q, labels, columns = COUPLED.data(L)
    boundary = 2*L+1
    old_rows = [row for row in labels if row[0] <= boundary+1]
    degree = boundary+2
    new_rows = [(degree, n) for n in range(-3*L-1, -3*L+3)]
    new_rows += [(degree, n) for n in range(3*L-2, 3*L+2)]
    columns = [column for column in columns
               if COUPLED.valuation(column) <= boundary+1]
    stirling = NEWTON.stirling2_table(degree)
    matrix = nmod_mat(len(old_rows)+8, len(columns), prime)
    for i, row in enumerate(old_rows+new_rows):
        for j, column in enumerate(columns):
            value = NEWTON.scaled_entry(row[0], row[1], column, stirling)
            if value:
                matrix[i, j] = value % prime
    old = nmod_mat(len(old_rows), len(columns), prime)
    for i in range(len(old_rows)):
        for j in range(len(columns)):
            old[i, j] = matrix[i, j]
    ranks = old.rank(), matrix.rank()
    assert ranks == (len(old_rows), len(old_rows)+8)
    # A full-row-rank reduction modulo one prime exhibits a nonzero integer
    # minor, hence proves the same rank over Q (it is not a heuristic test).
    return ranks


if __name__ == "__main__":
    certificate = boundary_certificate()
    small = {L: direct_small_degree(L) for L in (2, 3, 4)}
    coupled = {L: direct_four_endpoint_degree(L) for L in (2, 3, 4, 5)}
    print({"universal_boundary": certificate, "small_exact_ranks": small,
           "coupled_four_endpoint_ranks": coupled})
    print("PASS: the second clean endpoint jump has coupled rank eight for every L>=2")
