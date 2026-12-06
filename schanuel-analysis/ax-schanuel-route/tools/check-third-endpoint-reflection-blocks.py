#!/usr/bin/env python3
"""Exact reflection-block certificates for the third clean endpoint page.

For s=3 the current degree is q=2L+4 and contributes six positive and six
negative endpoint rows.  In the overlap range the two endpoint fans do not
separate columnwise.  Nevertheless reflection splits the entire prefix map
into its even and odd eigenspaces.  Full rank modulo a prime exhibits a
nonzero integer maximal minor, and therefore proves the corresponding rank
over Q.
"""

from __future__ import annotations

import importlib.util
import argparse
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "third_reflection")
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


def audit(L: int, prime: int = 1_000_003):
    assert L >= 3  # s=3 is clean exactly when 3<=2L-2.
    _Q, labels, staircase = COUPLED.data(L)
    current_q = 2 * L + 4
    old_rows = [row for row in labels if row[0] < current_q]
    positive = [(current_q, n) for n in range(3 * L - 3, 3 * L + 3)]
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

    # scaled_entry recomputes the same amplitude polynomial for every row.
    # Cache it once per column; this is only a speedup, not a new formula.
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

    plus_old = parity_matrix(old_plus, plus_columns, 1, entry, prime)
    minus_old = parity_matrix(old_minus, minus_columns, -1, entry, prime)
    plus_all = parity_matrix(old_plus + new_representatives,
                             plus_columns, 1, entry, prime)
    minus_all = parity_matrix(old_minus + new_representatives,
                              minus_columns, -1, entry, prime)

    ranks = {
        "plus": (plus_old.rank(), plus_all.rank()),
        "minus": (minus_old.rank(), minus_all.rank()),
    }
    assert ranks["plus"] == (len(old_plus), len(old_plus) + 6)
    assert ranks["minus"] == (len(old_minus), len(old_minus) + 6)
    # Since the parity changes of basis are invertible over Q, these two
    # certificates prove a twelve-dimensional jump in the original matrix.
    return {
        "L": L,
        "support_regime": "separated" if L >= 7 else "overlap",
        "old_rows": len(old_rows),
        "source_orbits": (len(plus_columns), len(minus_columns)),
        "parity_old_rows": (len(old_plus), len(old_minus)),
        "parity_ranks": ranks,
        "total_jump": ((plus_all.rank() - plus_old.rank())
                       + (minus_all.rank() - minus_old.rank())),
        "prime": prime,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int,
                        default=[3, 4, 5, 6])
    args = parser.parse_args()
    reports = [audit(L) for L in args.degrees]
    for report in reports:
        print(report, flush=True)
    print("PASS: every requested third clean endpoint jump has rank twelve")
