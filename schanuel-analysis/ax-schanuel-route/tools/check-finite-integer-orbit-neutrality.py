#!/usr/bin/env python3
"""Exact toy checks for Note 1794.

The proof in the note is all-n and formal.  This script checks the
substitution/Groebner statement for n=1, Q={1,2,3}, and the additive-rank
statement for several finite level sets.
"""

import sympy as sp


def check_orbit_ideal():
    x1, x2, x3, y1, y2, y3 = sp.symbols("x1 x2 x3 y1 y2 y3")
    generators = [x2 - 2*x1, x3 - 3*x1, y2 - y1**2, y3 - y1**3]
    gb = sp.groebner(generators, x3, x2, y3, y2, x1, y1)

    tests = [
        x3*y2 + x2*y3 + y2**2,
        (x3-x2)**3 + y3*y2 - 7*x1,
        x2*x3*y2*y3 + y3**2,
    ]
    for f in tests:
        remainder = gb.reduce(f)[1]
        expected = sp.expand(f.subs({x2: 2*x1, x3: 3*x1,
                                     y2: y1**2, y3: y1**3}, simultaneous=True))
        assert sp.expand(remainder - expected) == 0

    # Add one base equation and verify that all transported versions reduce
    # to its level-one consequence.
    base = x1 + y1 - 2
    gb_v = sp.groebner(generators + [base], x3, x2, y3, y2, x1, y1)
    assert gb_v.reduce(x2 + 2*y1 - 4)[1] == 0
    assert gb_v.reduce(x3 + 3*y1 - 6)[1] == 0


def check_additive_rank():
    for levels in ([1], [1, 2], [1, 2, 3, 7], [1, 5, 11, 19, 23]):
        n = 4
        rows = []
        for q in levels:
            for i in range(n):
                row = [0] * n
                row[i] = q
                rows.append(row)
        assert sp.Matrix(rows).rank() == n


if __name__ == "__main__":
    check_orbit_ideal()
    check_additive_rank()
    print("PASS: finite integer-orbit stacking is a closed-copy/Ax-neutral toy model")

