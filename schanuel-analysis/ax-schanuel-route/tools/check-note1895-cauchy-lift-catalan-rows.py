#!/usr/bin/env python3
"""Exact checks for Note 1895."""

import importlib.util
from itertools import combinations
from pathlib import Path

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


ferrers = load("ferrers1895", "explore-ferrers-laguerre-index-sets.py")
cauchy = load("cauchy1895", "explore-cauchy-lift-catalan-rows.py")


def main() -> None:
    # Partition map and explicit sorting sign.
    assert ferrers.partition_of((0, 2, 4, 5)) == (2, 2, 1, 0)
    assert ferrers.canonical_sign((2, 0, 1)) == 1
    assert ferrers.canonical_sign((1, 0, 2)) == -1

    # Endpoint overlap rank and forced monomial factor.
    reduced, content, overlap = ferrers.reduced_polynomial(
        (0, 2, 4, 5), (1, 2, 5, 6)
    )
    assert overlap == 2 and reduced.degree() == 2 and content > 0

    # Catalan Chebyshev rows are integral and have symmetric/antisymmetric pairs.
    p_rows, d_rows = cauchy.catalan_rows(6, 2, 1, 10)
    assert all(row.domain == sp.ZZ for row in p_rows+d_rows)
    assert p_rows[1] == p_rows[3]
    assert d_rows[1] == -d_rows[3]
    assert d_rows[2].is_zero

    # Exact Cauchy--Binet identity for the split toy.
    n, b, q, g, h, length, c_parameter = 3, 1, 1, 1, 1, 5, 6
    p_rows, d_rows = cauchy.catalan_rows(n, g, h, c_parameter)
    pa, pb = cauchy.endpoint_matrices(p_rows, length)
    _, db = cauchy.endpoint_matrices(d_rows, length)
    v = cauchy.beta_matrix(n, length, b, q)
    w = cauchy.beta_matrix(n, length, b+1, q)
    p_only = (cauchy.s*pa-pb)*v
    assert sp.cancel(p_only.det()) == 0 and p_only.rank() == n-1
    xmatrix = (cauchy.s*pa).row_join(-db)
    ymatrix = v.col_join(w)
    direct = sp.cancel((xmatrix*ymatrix).det(method="domain-ge"))
    expansion = 0
    for subset in combinations(range(2*length), n):
        expansion += xmatrix.extract(range(n), subset).det() * \
                     ymatrix.extract(subset, range(n)).det()
    assert sp.cancel(direct-expansion) == 0 and direct != 0

    primitive, _, _ = cauchy.integral_polynomial(direct)
    mp.mp.dps = 100
    assert cauchy.logabs_at(primitive, mp.e+mp.pi) > 0

    print("Note 1895 finite Cauchy/Catalan ledgers: PASS")


if __name__ == "__main__":
    main()
