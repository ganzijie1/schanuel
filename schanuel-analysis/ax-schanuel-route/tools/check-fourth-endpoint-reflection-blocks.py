#!/usr/bin/env python3
"""Finite reflection-block certificates for the fourth clean endpoint page.

For s=4 the current degree is q=2L+5 and contributes eight positive and
eight negative endpoint rows.  Reflection splits the entire prefix map into
its even and odd eigenspaces.  Full row rank modulo a prime exhibits a
nonzero integer maximal minor and hence proves the asserted rank over Q for
each explicitly checked L.  No interpolation in L is made here.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
S = 4


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py",
               "fourth_reflection")
NEWTON = COUPLED.NEWTON


def reflect(column):
    i, j, u, v = column
    return (j, i, v, u)


def source_orbits(columns):
    available = set(columns)
    plus, minus = [], []
    while available:
        column = min(available)
        mate = reflect(column)
        assert mate in available
        available.remove(column)
        if mate == column:
            plus.append(column)
        else:
            available.remove(mate)
            representative = min(column, mate)
            plus.append(representative)
            minus.append(representative)
    return plus, minus


def parity_rows(rows, sign):
    """Represent target reflection orbits by n>=0 (plus) or n>0 (minus)."""
    rowset = set(rows)
    answer = []
    for q, n in sorted(rows):
        assert (q, -n) in rowset
        if n > 0 or (sign == 1 and n == 0):
            answer.append((q, n))
    return answer


def parity_matrix(rows, orbit_columns, sign, entry, prime):
    matrix = nmod_mat(len(rows), len(orbit_columns), prime)
    for i, (q, n) in enumerate(rows):
        for j, column in enumerate(orbit_columns):
            value = entry(q, n, column)
            mate_value = entry(q, n, reflect(column))
            combined = value + sign * mate_value
            if combined:
                matrix[i, j] = combined % prime
    return matrix


def full_row_rank_prefix(old_rows, new_rows, orbit_columns, sign, entry,
                         prime):
    """Find a deterministic column-prefix full-rank certificate.

    A full-row-rank submatrix is already a certificate for the complete map.
    Starting near square keeps the finite-L audits manageable; doubling is
    only a search strategy and every returned rank is recomputed exactly.
    """
    needed = len(old_rows) + len(new_rows)
    width = min(len(orbit_columns), max(needed + 64, 2 * needed))
    while True:
        selected = orbit_columns[:width]
        old = parity_matrix(old_rows, selected, sign, entry, prime)
        full = parity_matrix(old_rows + new_rows, selected,
                             sign, entry, prime)
        ranks = old.rank(), full.rank()
        if ranks == (len(old_rows), needed):
            return ranks, width
        if width == len(orbit_columns):
            raise AssertionError((sign, ranks, len(old_rows), needed, width))
        width = min(len(orbit_columns), 2 * width)


def audit(L: int, prime: int = 1_000_003):
    assert L >= 3  # s=4 is clean exactly when 4<=2L-2.
    _Q, labels, staircase = COUPLED.data(L)
    current_q = 2 * L + 1 + S
    old_rows = [row for row in labels if row[0] < current_q]
    positive = [(current_q, n) for n in range(3 * L - S, 3 * L + S)]
    negative = [(q, -n) for q, n in reversed(positive)]
    assert all(row in labels for row in positive + negative)

    columns = [column for column in staircase
               if COUPLED.valuation(column) < current_q]
    assert set(map(reflect, columns)) == set(columns)
    plus_columns, minus_columns = source_orbits(columns)
    old_plus = parity_rows(old_rows, 1)
    old_minus = parity_rows(old_rows, -1)
    new_representatives = positive
    stirling = NEWTON.stirling2_table(current_q)

    amplitudes = {column: NEWTON.amplitude_coefficients(
        abs(column[0] - column[1]), min(column[0], column[1]))
        for column in columns}
    factorials = [factorial(k) for k in range(current_q + 1)]

    def entry(q, n, column):
        i, j, u, v = column
        e, r = i-j, min(i, j)
        answer = 0
        for h, amplitude in enumerate(amplitudes[column]):
            remaining = q-r-h
            numerator = remaining+n-e
            if remaining < 0 or numerator & 1:
                continue
            p = numerator // 2
            zeta = remaining-p
            if p < u or zeta < v:
                continue
            answer += (factorials[q]*amplitude*factorials[u]*stirling[p][u]
                       *factorials[v]*stirling[zeta][v]
                       // (factorials[p]*factorials[zeta]))
        return answer

    plus_ranks, plus_width = full_row_rank_prefix(
        old_plus, new_representatives, plus_columns, 1, entry, prime)
    minus_ranks, minus_width = full_row_rank_prefix(
        old_minus, new_representatives, minus_columns, -1, entry, prime)
    ranks = {"plus": plus_ranks, "minus": minus_ranks}
    expected = 2 * S
    assert ranks["plus"] == (len(old_plus), len(old_plus) + expected)
    assert ranks["minus"] == (len(old_minus), len(old_minus) + expected)
    return {
        "L": L,
        "support_regime": "separated" if L >= 2*S+1 else "overlap",
        "old_rows": len(old_rows),
        "source_orbits": (len(plus_columns), len(minus_columns)),
        "certificate_columns": (plus_width, minus_width),
        "parity_old_rows": (len(old_plus), len(old_minus)),
        "parity_ranks": ranks,
        "total_jump": ((plus_ranks[1] - plus_ranks[0])
                       + (minus_ranks[1] - minus_ranks[0])),
        "prime": prime,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int,
                        default=list(range(3, 9)))
    args = parser.parse_args()
    for L in args.degrees:
        report = audit(L)
        print(report, flush=True)
    print("PASS: every requested fourth clean endpoint jump has rank sixteen")
