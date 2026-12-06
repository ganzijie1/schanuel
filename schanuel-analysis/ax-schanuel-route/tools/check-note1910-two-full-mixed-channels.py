#!/usr/bin/env python3
"""Exact checks for Note 1910's Catalan mirror split."""

import importlib.util
from pathlib import Path
import sympy as sp


def load_explorer():
    path = Path(__file__).with_name("explore-cauchy-lift-catalan-rows.py")
    spec = importlib.util.spec_from_file_location("catalan_explorer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def symbolic_mirror_check(g):
    s = sp.symbols("s")
    n = 2*g+1
    # Generic row vectors of length n; enough to verify the universal
    # determinant factor without using any special endpoint formula.
    avec = [sp.symbols(f"a{d}_0:{n}") for d in range(g+1)]
    bvec = [None] + [sp.symbols(f"b{d}_0:{n}") for d in range(1, g+1)]
    rows = []
    for r in range(n):
        d = abs(r-g)
        if d == 0:
            rows.append([s*x for x in avec[0]])
        else:
            sign = -1 if r < g else 1
            rows.append([s*avec[d][j] + sign*bvec[d][j] for j in range(n)])
    left = sp.det(sp.Matrix(rows))
    stacked = [list(avec[d]) for d in range(g+1)] + [list(bvec[d]) for d in range(1, g+1)]
    right = 2**g * s**(g+1) * sp.det(sp.Matrix(stacked))
    # The row reordering contributes a fixed sign depending on g.
    assert sp.expand(left-right) == 0 or sp.expand(left+right) == 0


def actual_packet_check():
    m = load_explorer()
    for n in (3, 4, 5):
        b = q = g = h = 1
        length = n+b+q
        c_parameter = length+g
        p_rows, d_rows = m.catalan_rows(n, g, h, c_parameter)
        pa, pb = m.endpoint_matrices(p_rows, length)
        da, db = m.endpoint_matrices(d_rows, length)
        v = m.beta_matrix(n, length, b, q)
        w = m.beta_matrix(n, length, b+1, q)
        old = m.s*pa*v-db*w
        two = (m.s*pa-pb)*v+(m.s*da-db)*w
        old_poly = sp.Poly(sp.cancel(old.det()), m.s)
        two_poly = sp.Poly(sp.cancel(two.det()), m.s)
        pairs = min(g, n-1-g)
        assert min(k[0] for k, c in old_poly.terms() if c) >= pairs+1
        assert two.rank() == n
        assert two_poly.degree() == n
        assert two_poly.eval(0) != 0
        assert two_poly.LC() != 0


def main():
    symbolic_mirror_check(1)
    symbolic_mirror_check(2)
    actual_packet_check()
    print("Note 1910 two-full-mixed-channel checks: PASS")


if __name__ == "__main__":
    main()
