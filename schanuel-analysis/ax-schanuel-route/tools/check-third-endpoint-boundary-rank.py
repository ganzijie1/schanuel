#!/usr/bin/env python3
"""Exact and modular boundary audit for the third clean endpoint page (s=3)."""

from __future__ import annotations

import importlib.util
from functools import lru_cache
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpq, fmpq_mat, nmod_mat

HERE = Path(__file__).resolve().parent
B, R, D = 19, 32, 7
TYPES = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
              for v in range((D-a-r)//2+1))
assert len(TYPES) == 40


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "third_boundary")
NEWTON = COUPLED.NEWTON


@lru_cache(None)
def s2(n, k):
    if k < 0 or k > n:
        return 0
    return sum((-1)**(k-j)*comb(k, j)*j**n for j in range(k+1)) // factorial(k)


@lru_cache(None)
def s1_signed(n, k):
    if k < 0 or k > n:
        return 0
    # log(1+T)^k = k! sum_{n>=k} s(n,k) T^n/n!.
    row = [0]*(n+1)
    row[0] = 1
    for m in range(n):
        nxt = [0]*(n+1)
        for j in range(m+1):
            nxt[j] -= m*row[j]
            nxt[j+1] += row[j]
        row = nxt
    return row[k]


@lru_cache(None)
def tw_coefficient(family, d, k):
    """[t^k w^d] of the normalized endpoint family."""
    a, r, v = family
    answer = Fraction(0)
    for alpha in range(r+1):
        for h in range(v, k+1):
            beta = k-r-alpha-h
            if beta < 0 or d != a+r+alpha+beta+2*h:
                continue
            if a == 0 and beta:
                continue
            neg = 1 if beta == 0 else (-1)**beta*comb(a+beta-1, beta)
            answer += Fraction(comb(r, alpha)*2**(r-alpha)*neg
                               *factorial(v)*s2(h, v), factorial(h))
    return answer


def normalized_jets(maximum=B+3):
    logs = [[Fraction(0) for _ in range(maximum+1)] for _ in range(R)]
    for k in range(R):
        for q in range(k, maximum+1):
            logs[k][q] = Fraction(factorial(k)*s1_signed(q, k), factorial(q))
    jets = [[[Fraction(0) for _ in range(maximum+1)] for _ in TYPES]
            for _ in range(R)]
    for d in range(R):
        for j, family in enumerate(TYPES):
            for q in range(maximum+1):
                jets[d][j][q] = sum(tw_coefficient(family, d, k)*logs[k][q]
                                    for k in range(q+1))
    return jets, logs


def extended_normalized_jets(deficits=50, maximum=B+3):
    """Jets through the last non-tail deficit d=49."""
    logs = [[Fraction(0) for _ in range(maximum+1)] for _ in range(deficits)]
    for k in range(deficits):
        for q in range(k, maximum+1):
            logs[k][q] = Fraction(factorial(k)*s1_signed(q, k), factorial(q))
    jets = [[[Fraction(0) for _ in range(maximum+1)] for _ in TYPES]
            for _ in range(deficits)]
    for d in range(deficits):
        for j, family in enumerate(TYPES):
            for q in range(maximum+1):
                jets[d][j][q] = sum(tw_coefficient(family, d, k)*logs[k][q]
                                    for k in range(q+1))
    return jets, logs


def normalized_row(jets, degree, deficit):
    row = [Fraction(0)]*(len(TYPES)*B)
    for u in range(min(B-1, degree)+1):
        q = degree-u
        for j in range(len(TYPES)):
            row[u*len(TYPES)+j] = jets[deficit][j][q]
    return row


def actual_row(jets, logs, ell, degree, deficit):
    numeric = isinstance(ell, int) and ell >= 0
    row = [Fraction(0) if numeric else sp.Rational(0)]*(len(TYPES)*B)
    for u in range(min(B-1, degree)+1):
        q = degree-u
        for j in range(len(TYPES)):
            value = 0
            for k in range(deficit+1):
                for h in range(q+1):
                    binomial = comb(ell, k) if numeric and k <= ell else (
                        0 if numeric else sp.binomial(ell, k))
                    value += binomial*logs[k][h]*jets[deficit-k][j][q-h]
            row[u*len(TYPES)+j] = value if numeric else sp.expand_func(value)
    return row


def fmpq_matrix(rows):
    matrix = fmpq_mat(len(rows), len(rows[0]))
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                if isinstance(value, Fraction):
                    matrix[i, j] = fmpq(value.numerator, value.denominator)
                else:
                    value = sp.Rational(value)
                    matrix[i, j] = fmpq(int(value.p), int(value.q))
    return matrix


def nmod_matrix(rows, prime=1_000_003):
    matrix = nmod_mat(len(rows), len(rows[0]), prime)
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                if isinstance(value, Fraction):
                    numerator, denominator = value.numerator, value.denominator
                else:
                    value = sp.Rational(value)
                    numerator, denominator = int(value.p), int(value.q)
                matrix[i, j] = numerator*pow(denominator, -1, prime) % prime
    return matrix


def stable_numeric_ranks(ell_value=0):
    jets, logs = normalized_jets()
    lower = [normalized_row(jets, q, d) for q in range(B) for d in range(R)]
    layers = [[normalized_row(jets, B, d) for d in range(2, R)]]
    for degree in (B+1, B+2):
        layers.append([actual_row(jets, logs, ell_value, degree, d)
                       for d in range(2, R)])
    layers.append([actual_row(jets, logs, ell_value, B+3, d)
                   for d in range(2, 8)])
    rows = list(lower)
    ranks = [nmod_matrix(rows).rank()]
    for layer in layers:
        rows += layer
        ranks.append(nmod_matrix(rows).rank())
    assert ranks == [376, 406, 436, 466, 472], ranks
    return ranks


def omitted_deficit_audit():
    """Check whether the only gauge-dangerous deficits 0,1 are already old."""
    jets, _logs = normalized_jets()
    rows = [normalized_row(jets, q, d) for q in range(B) for d in range(R)]
    rows += [normalized_row(jets, B, d) for d in range(2, R)]
    report = []
    for degree in range(B, B+3):
        base_rank = nmod_matrix(rows).rank()
        augmented = rows + [normalized_row(jets, degree, d) for d in (0, 1)]
        omitted_rank = nmod_matrix(augmented).rank()
        omitted_rows = [normalized_row(jets, degree, d) for d in (0, 1)]
        assert all(not any(row) for row in omitted_rows)
        report.append((degree, base_rank, omitted_rank, "identically_zero"))
        if degree < B+2:
            rows += [normalized_row(jets, degree+1, d) for d in range(2, R)]
    return report


def extended_boundary_ranks(prime=1_000_003, exact=False):
    """All non-tail old deficits: lower d=0..49 and boundary d=2..49."""
    jets, _logs = extended_normalized_jets()
    layers = []
    layers.append([normalized_row(jets, q, d)
                   for q in range(B) for d in range(50)])
    for degree in (B, B+1, B+2):
        layers.append([normalized_row(jets, degree, d) for d in range(2, 50)])
    layers.append([normalized_row(jets, B+3, d) for d in range(2, 8)])
    rows = []
    ranks = []
    for layer in layers:
        rows += layer
        ranks.append((fmpq_matrix(rows) if exact else
                      nmod_matrix(rows, prime)).rank())
    assert ranks[-1]-ranks[-2] == 6, ranks
    # The dangerous gauge rows are literally zero also in the extended model.
    assert all(not any(normalized_row(jets, q, d))
               for q in (B, B+1, B+2) for d in (0, 1))
    return ranks


def direct_coupled_degree(L, prime=1_000_003):
    """Exact certificate via a full-row-rank minor modulo prime."""
    _Q, labels, columns = COUPLED.data(L)
    boundary = 2*L+1
    old_rows = [row for row in labels if row[0] <= boundary+2]
    degree = boundary+3
    new_rows = [(degree, n) for n in range(-3*L-2, -3*L+4)]
    new_rows += [(degree, n) for n in range(3*L-3, 3*L+3)]
    columns = [column for column in columns
               if COUPLED.valuation(column) <= boundary+2]
    stirling = NEWTON.stirling2_table(degree)
    matrix = nmod_mat(len(old_rows)+12, len(columns), prime)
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
    assert ranks == (len(old_rows), len(old_rows)+12), (L, ranks, len(old_rows))
    return ranks


if __name__ == "__main__":
    extended = extended_boundary_ranks(exact=True)
    gauge = omitted_deficit_audit()
    print({"extended_d0_through_d49_ranks": extended,
           "symbolic_unit_gauge_omitted_rows": gauge})
    print("PASS: the complete d<=49 old boundary gains six, uniformly in the symbolic unit gauge")
    print("TAIL INTERFACE: combine with the companion d>=50 t^3 recurrence")
