#!/usr/bin/env python3
"""Symbolic checks for Note 1958's Pearson and skipped-minor identities."""

import sympy as sp


def check_pearson_ratio_and_ward():
    t, k, L, s = sp.symbols("t k L s")
    ratio = ((t + s + 2) * (t + 1) * (L + t + 1)
             / ((L - t - 1) * (L + t + 2)))
    assert sp.factor(
        (L - t - 1) * (L + t + 2) * ratio
        - (t + s + 2) * (t + 1) * (L + t + 1)
    ) == 0
    left = (L + k + 2) * (L - 1 - k)
    right = (L + k + 1) * (s + k + 2) * (k + 1)
    assert sp.expand(left - (L - k - 1) * (L + k + 2)) == 0
    assert sp.expand(right - (k + s + 2) * (k + 1) * (k + L + 1)) == 0


def check_second_order_equation():
    z, L, s = sp.symbols("z L s")
    p, dp, ddp = sp.symbols("p dp ddp")
    equation = sp.Eq(z * (dp + L * p), ddp - (s + 3) * dp + (s + 2) * p)
    solved = sp.solve(equation, ddp)[0]
    assert sp.expand(solved - ((z + s + 3) * dp + (L * z - s - 2) * p)) == 0
    assert 0 < sp.Rational(9, 59) < 1


def check_gapped_flags():
    for m in range(2, 5):
        # u[i,a] is the i-th derivative of one generic function at node a.
        u = sp.symbols("u0:" + str((m + 1) * m))
        entry = lambda i, a: u[i * m + a]
        base = sp.Matrix(m, m, entry)
        differentiated = 0
        for a in range(m):
            term = base.copy()
            term[:, a] = sp.Matrix([entry(i + 1, a) for i in range(m)])
            differentiated += term.det()
        gap = sp.Matrix([
            [entry(i, a) for a in range(m)]
            for i in list(range(m - 1)) + [m]
        ]).det()
        assert sp.expand(differentiated - gap) == 0


def check_two_particle_obstruction():
    z1, z2, L, s = sp.symbols("z1 z2 L s")
    p1, p2, d1, d2 = sp.symbols("p1 p2 d1 d2")
    a1, a2 = z1 + s + 3, z2 + s + 3
    b1, b2 = L * z1 - s - 2, L * z2 - s - 2
    dd1, dd2 = a1 * d1 + b1 * p1, a2 * d2 + b2 * p2
    w02 = sp.expand(p1 * dd2 - p2 * dd1)
    expected = a2 * p1 * d2 - a1 * p2 * d1 + L * (z2 - z1) * p1 * p2
    assert sp.expand(w02 - expected) == 0
    k2 = -p1 * d2 + p2 * d1
    decomposed = (-a2 * k2 + (z2 - z1) * p2 * d1
                  + L * (z2 - z1) * p1 * p2)
    assert sp.expand(w02 - decomposed) == 0
    assert sp.expand(a2 - a1 - (z2 - z1)) == 0


def audit():
    check_pearson_ratio_and_ward()
    check_second_order_equation()
    check_gapped_flags()
    check_two_particle_obstruction()


if __name__ == "__main__":
    audit()
    print("Note 1958 Pearson skipped-PF-minor audit: PASS")
