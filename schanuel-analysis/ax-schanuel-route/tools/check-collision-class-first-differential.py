#!/usr/bin/env python3
"""Check the leading collision classes and their first differential.

The mathematical formulas are in Note 1034.  No pivot or RREF choice is
used here.
"""

from __future__ import annotations

import importlib.util
from collections import defaultdict
from fractions import Fraction
from math import factorial
from pathlib import Path

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NEWTON = load("check-newton-amplitude-central-staircase.py", "collision_newton")


def full_columns(L: int):
    for e in range(-L, L + 1):
        for r in range(L - abs(e) + 1):
            i, j = r + max(e, 0), r + max(-e, 0)
            for u in range(2 * L + 1):
                for v in range(2 * L + 1):
                    yield i, j, u, v


def eruv(column):
    i, j, u, v = column
    return i - j, min(i, j), u, v


def predicted_unscaled_first_two(column):
    e, r, u, v = eruv(column)
    q0, n0 = r + u + v, e + u - v
    leading = {(q0, n0): Fraction(2**r)}
    correction = {
        (q0 + 1, n0): Fraction(2**r) * (abs(e) + Fraction(r, 2)),
        (q0 + 1, n0 + 1): Fraction(2**r * u, 2),
        (q0 + 1, n0 - 1): Fraction(2**r * v, 2),
    }
    return leading, correction


def exact_unscaled_entry(q, n, column, stirling):
    return Fraction(NEWTON.scaled_entry(q, n, column, stirling), factorial(q))


def audit_general_formula(max_L=4, max_q0=5):
    checked = 0
    stirling = NEWTON.stirling2_table(max_q0 + 1)
    for L in range(1, max_L + 1):
        for column in full_columns(L):
            e, r, u, v = eruv(column)
            q0, n0 = r + u + v, e + u - v
            if q0 > max_q0:
                continue
            leading, correction = predicted_unscaled_first_two(column)
            assert exact_unscaled_entry(q0, n0, column, stirling) == leading[(q0, n0)]
            for n in (n0 - 1, n0, n0 + 1):
                assert exact_unscaled_entry(q0 + 1, n, column, stirling) == correction.get(
                    (q0 + 1, n), Fraction(0)
                )
            checked += 1
    return checked


def degree_one_columns(L: int):
    result = []
    for e in range(-L, L + 1):
        result.extend(((e + max(0, -e), max(0, -e), 1, 0),
                       (e + max(0, -e), max(0, -e), 0, 1)))
    for e in range(-L + 1, L):
        i, j = 1 + max(e, 0), 1 + max(-e, 0)
        result.append((i, j, 0, 0))
    return result


def q1_groups(L: int):
    groups = defaultdict(list)
    for column in degree_one_columns(L):
        e, r, u, v = eruv(column)
        assert r + u + v == 1
        groups[e + u - v].append(column)
    return groups


def d1_matrix(L: int):
    """Columns D_n then K_n; rows E_-L,...,E_L."""
    indices = list(range(-L + 1, L))
    rows = list(range(-L, L + 1))
    row = {n: k for k, n in enumerate(rows)}
    matrix = fmpz_mat(len(rows), 2 * len(indices))
    for column, n in enumerate(indices):
        matrix[row[n], column] = 2 * (abs(n - 1) - abs(n + 1))
        matrix[row[n + 1], column] = 1
        matrix[row[n - 1], column] = -1
        kcol = len(indices) + column
        matrix[row[n], kcol] = 2 + 4 * abs(n) - 2 * abs(n - 1) - 2 * abs(n + 1)
        matrix[row[n + 1], kcol] = -1
        matrix[row[n - 1], kcol] = -1
    return matrix


def audit_q1(L: int):
    groups = q1_groups(L)
    triples = [n for n, group in groups.items() if len(group) == 3]
    singletons = [n for n, group in groups.items() if len(group) == 1]
    assert triples == list(range(-L + 1, L))
    assert len(singletons) == 4
    assert all(len(group) in (1, 3) for group in groups.values())

    # Check D_n and K_n directly against the exact q=2 transformed entries.
    stirling = NEWTON.stirling2_table(2)
    rows = list(range(-L, L + 1))
    formula = d1_matrix(L)
    for offset, n in enumerate(triples):
        U = (max(n - 1, 0), max(1 - n, 0), 1, 0)
        V = (max(n + 1, 0), max(-n - 1, 0), 0, 1)
        R = (1 + max(n, 0), 1 + max(-n, 0), 0, 0)
        for row_index, spectral in enumerate(rows):
            d_value = (NEWTON.scaled_entry(2, spectral, U, stirling)
                       - NEWTON.scaled_entry(2, spectral, V, stirling))
            k_value = (NEWTON.scaled_entry(2, spectral, R, stirling)
                       - NEWTON.scaled_entry(2, spectral, U, stirling)
                       - NEWTON.scaled_entry(2, spectral, V, stirling))
            assert d_value == formula[row_index, offset]
            assert k_value == formula[row_index, len(triples) + offset]
            h_value = (2 * NEWTON.scaled_entry(2, spectral, U, stirling)
                       - NEWTON.scaled_entry(2, spectral, R, stirling))
            expected_h = ((4 * abs(n - 1) - 2 - 4 * abs(n)) if spectral == n else 0)
            expected_h += 2 if spectral == n + 1 else 0
            assert h_value == expected_h == d_value - k_value

    rank = formula.rank()
    expected_rank = 2 if L == 1 else 4 if L == 2 else 2 * L + 1
    expected_nullity = 0 if L == 1 else 2 if L == 2 else 2 * L - 3
    assert rank == expected_rank
    assert formula.ncols() - rank == expected_nullity
    return {
        "L": L,
        "leading_kernel": formula.ncols(),
        "d1_rank": rank,
        "residual": expected_nullity,
    }


if __name__ == "__main__":
    print({"general_columns_checked": audit_general_formula()})
    for degree in range(1, 41):
        result = audit_q1(degree)
        if degree <= 5 or degree in (10, 20, 40):
            print(result)
    print("PASS: collision classes and the q0=1 first differential audited")
