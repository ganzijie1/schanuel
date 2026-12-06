#!/usr/bin/env python3
"""Cauchy homogeneity and the minimal filtered-birth cancellation audit."""

from __future__ import annotations

import importlib.util
from itertools import combinations
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
lam = sp.symbols("lambda")


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FIT = load("check-log-border-fitting-small-L.py", "cauchy_filtered_fitting")


def parse_entry(value):
    return sp.sympify(value.replace("lambda", "lam"), locals={"lam": lam})


def greedy_rows(matrix):
    chosen = []
    rank = 0
    for row in range(matrix.rows):
        candidate = chosen + [row]
        new_rank = matrix[candidate, :].rank()
        if new_rank > rank:
            chosen.append(row)
            rank = new_rank
    return chosen


def bernstein_coefficients(poly):
    P = sp.Poly(sp.expand(poly), lam, domain=sp.QQ)
    n = P.degree()
    return [sp.factor(sum(sp.Rational(sp.binomial(k, j), sp.binomial(n, j))
                          * P.nth(j) for j in range(k + 1)))
            for k in range(n + 1)]


def l_network_entry(row, column, sign):
    p, k = row
    u, v = column
    vertical = (lam ** (k - v) / sp.Rational(k - v + 1)
                if p == u and k >= v else 0)
    horizontal = (sign * lam ** (p - v - 1) / sp.Rational(p - v)
                  if k == u - 1 and p >= v + 1 else 0)
    return sp.factor(vertical + horizontal)


def check_cauchy_homogeneity():
    # The two arms have the same degree at their intersection.  Hence the
    # whole gauged matrix is D_row(lambda) C D_col(lambda)^(-1).
    rows = [(p, k) for p in range(5) for k in range(5)]
    columns = [(u, v) for u in range(5) for v in range(5)]
    for sign in (1, -1):
        for row in rows:
            for column in columns:
                value = l_network_entry(row, column, sign)
                exponent = sum(row) - sum(column)
                at_one = l_network_entry(row, column, sign).subs(lam, 1)
                expected = 0 if at_one == 0 else sp.factor(lam ** exponent * at_one)
                assert sp.factor(value - expected) == 0

        # Audit representative arbitrary minors, including clipped/Ferrers
        # submatrices.  The identity itself proves all orders; this loop is a
        # regression check for signs and exponents.
        test_rows = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]
        test_columns = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]
        for size in (1, 2, 3):
            for rs in combinations(test_rows, size):
                for cs in combinations(test_columns, size):
                    matrix = sp.Matrix([[l_network_entry(r, c, sign) for c in cs]
                                        for r in rs])
                    determinant = sp.factor(matrix.det())
                    exponent = sum(map(sum, rs)) - sum(map(sum, cs))
                    expected = sp.factor(lam ** exponent * determinant.subs(lam, 1))
                    assert sp.factor(determinant - expected) == 0


def check_filtered_birth_counterexample():
    report = FIT.audit(1, "X")
    labels = report["active_row_labels"]
    presentation = sp.Matrix([[parse_entry(value) for value in row]
                              for row in report["active_presentation"]])
    first_jet = presentation.applyfunc(lambda value: sp.expand(value).coeff(lam, 1))
    endpoint = presentation.subs(lam, 1)
    local_rows = greedy_rows(first_jet)
    endpoint_rows = greedy_rows(endpoint)
    local_labels = [labels[row] for row in local_rows]
    endpoint_labels = [labels[row] for row in endpoint_rows]
    assert local_labels == [(3, 2), (4, 1)]
    assert endpoint_labels == [(4, 1), (4, 3)]

    local_minor = sp.factor(presentation[local_rows, :].det())
    endpoint_minor = sp.factor(presentation[endpoint_rows, :].det())
    first_birth_entry = sp.factor(presentation[local_rows[0], 0])
    first_birth_bernstein = bernstein_coefficients(
        sp.cancel(first_birth_entry / lam))
    assert sp.factor(first_birth_entry - lam * (lam - 1) / 2) == 0
    assert first_birth_entry.subs(lam, 1) == 0
    assert first_birth_bernstein == [sp.Rational(-1, 2), 0]
    assert sp.factor(local_minor - lam ** 2 * (1 - lam) / 2) == 0
    assert local_minor.subs(lam, 1) == 0
    local_bernstein = bernstein_coefficients(sp.cancel(local_minor / lam ** 2))
    assert local_bernstein == [sp.Rational(1, 2), 0]
    assert endpoint_minor.subs(lam, 1) != 0

    # These are genuine births for the natural total-degree prefix: the
    # first-jet ranks jump once at q=3 and once at q=4.
    prefix_ranks = {}
    for q in sorted(set(label[0] for label in labels)):
        prefix = [row for row, label in enumerate(labels) if label[0] <= q]
        prefix_ranks[q] = first_jet[prefix, :].rank()
    assert prefix_ranks == {3: 1, 4: 2}
    return {
        "local_filtered_birth_labels": local_labels,
        "endpoint_birth_labels": endpoint_labels,
        "first_jet_prefix_ranks": prefix_ranks,
        "minimal_singleton_birth": [local_labels[0]],
        "minimal_singleton_entry": str(first_birth_entry),
        "minimal_singleton_bernstein": [str(value) for value in first_birth_bernstein],
        "local_birth_minor": str(local_minor),
        "local_reduced_bernstein": [str(value) for value in local_bernstein],
        "local_birth_minor_at_1": str(local_minor.subs(lam, 1)),
        "endpoint_birth_minor": str(endpoint_minor),
        "endpoint_birth_minor_at_1": str(endpoint_minor.subs(lam, 1)),
    }


if __name__ == "__main__":
    check_cauchy_homogeneity()
    result = check_filtered_birth_counterexample()
    print(result, flush=True)
    print("PASS over Q: raw Cauchy homogeneity and minimal filtered-birth cancellation")
