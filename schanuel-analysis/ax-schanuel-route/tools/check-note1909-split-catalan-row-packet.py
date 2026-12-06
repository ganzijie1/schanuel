#!/usr/bin/env python3
"""Exact audit of Note 1909's first split Catalan row packet."""

import importlib.util
from itertools import combinations
from math import lcm
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "cauchy1895", HERE / "explore-cauchy-lift-catalan-rows.py"
)
CAUCHY = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CAUCHY)


def vp(value, prime=2):
    value = sp.Rational(value)
    numerator = abs(int(value.p))
    denominator = int(value.q)
    answer = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        answer += 1
    while denominator % prime == 0:
        denominator //= prime
        answer -= 1
    return answer


def lcm_prefix(limit):
    answer = 1
    for value in range(1, limit + 1):
        answer = lcm(answer, value)
    return answer


def main():
    n, g, h, length, c_parameter = 4, 1, 1, 8, 9
    p_rows, d_rows = CAUCHY.catalan_rows(n, g, h, c_parameter)
    pa, _ = CAUCHY.endpoint_matrices(p_rows, length)
    _, db = CAUCHY.endpoint_matrices(d_rows, length)
    v = CAUCHY.beta_matrix(n, length, 0, 0)
    w = CAUCHY.beta_matrix(n, length, 1, 0)
    xmatrix = pa.row_join(db)
    ymatrix = v.col_join(w)

    # Reflection identities and the two exact factorizations (2.3).
    assert p_rows[0] == p_rows[2]
    assert d_rows[0] == -d_rows[2]
    assert d_rows[1].is_zero
    for d_count in (1, 2):
        for p_features in combinations(range(length), n - d_count):
            for d_features in combinations(range(length), d_count):
                features = p_features + tuple(length + j for j in d_features)
                direct = xmatrix.extract(range(n), features).det()
                if d_count == 1:
                    factored = (
                        2
                        * pa.extract([0, 1, 3], p_features).det()
                        * db[0, d_features[0]]
                    )
                else:
                    factored = (
                        -2
                        * pa.extract([0, 1], p_features).det()
                        * db.extract([0, 3], d_features).det()
                    )
                assert direct == factored

    # The pure-P zero-surplus allocation of Note 1896 is killed by the row
    # reflection.  The same holds for every pure-P feature set.
    assert xmatrix.extract(range(n), (4, 5, 6, 7)).det() == 0
    assert all(
        xmatrix.extract(range(n), features).det() == 0
        for features in combinations(range(length), n)
    )

    ell = lcm_prefix(12)
    assert ell == 27720 and vp(ell) == 3
    statistics = {1: [], 2: []}
    nonzero = 0
    for features in combinations(range(2 * length), n):
        row_minor = xmatrix.extract(range(n), features).det()
        beta_minor = ymatrix.extract(features, range(n)).det()
        if not row_minor or not beta_minor:
            continue
        nonzero += 1
        d_count = sum(feature >= length for feature in features)
        assert d_count in statistics
        statistics[d_count].append(
            (vp(ell**n * row_minor * beta_minor), vp(row_minor), features)
        )

    assert nonzero == 763
    assert len(statistics[1]) == 301
    assert len(statistics[2]) == 462
    assert min(item[1] for item in statistics[1]) == 12
    assert min(item[1] for item in statistics[2]) == 14
    assert min(item[0] for item in statistics[1]) == 13
    assert min(item[0] for item in statistics[2]) == 16

    witness = (4, 5, 7, 9)
    row_minor = xmatrix.extract(range(n), witness).det()
    beta_minor = ymatrix.extract(witness, range(n)).det()
    assert vp(row_minor) == 12
    assert vp(beta_minor) == -11
    assert vp(ell**n * row_minor * beta_minor) == 13

    print("Note 1909 split Catalan row packet: PASS")


if __name__ == "__main__":
    main()
