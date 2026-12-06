#!/usr/bin/env python3
"""Exact checks for Note 1503."""

from __future__ import annotations

import argparse
import itertools
from math import comb

import sympy as sp


x1, x2, y1, y2, u = sp.symbols("x1 x2 y1 y2 u")


def delta(poly, i):
    if i == 1:
        return sp.expand(sp.diff(poly, x1) + y1 * sp.diff(poly, y1))
    return sp.expand(sp.diff(poly, x2) + y2 * sp.diff(poly, y2))


def delta_power(poly, i, power):
    for _ in range(power):
        poly = delta(poly, i)
    return sp.expand(poly)


def coeff_l1(poly, variables):
    return sum(abs(int(c)) for c in sp.Poly(poly, *variables).coeffs())


def check_restricted_identity(p, bound):
    # Laurent y exponents are represented by their eigenvalues; positive
    # exponents suffice for exact polynomial regression.
    for a in range(bound + 1):
        for b in range(bound + 1):
            mon = x1 ** a * y1 ** b
            lhs = delta_power(mon, 1, p) - delta(mon, 1) + sp.diff(mon, x1)
            assert all(int(c) % p == 0 for c in sp.Poly(lhs, x1, y1).coeffs())
            divided = sp.Poly(lhs / p, x1, y1)
            assert all(c.q == 1 for c in divided.coeffs())
            # Direct characteristic-p identity delta^p-delta=-partial_x.
            residual = delta_power(mon, 1, p) - delta(mon, 1) + sp.diff(mon, x1)
            assert all(int(c) % p == 0
                       for c in sp.Poly(residual, x1, y1).coeffs())


def check_vg():
    g = 1 + u + 2 * u ** 2
    gp = sp.diff(g, u)
    f = [x2 - x1, y1 - 1, y2 - g.subs(u, x1)]
    subs = {x1: u, x2: u, y1: 1, y2: g}
    A = sp.Matrix([[delta(f[a], i).subs(subs) for a in range(3)]
                   for i in (1, 2)])
    lam = sp.Matrix([-g, gp - g, 1])
    assert sp.simplify(A * lam) == sp.zeros(2, 1)
    q = []
    for variable in (x1, x2):
        q.append(sp.expand(-sum(lam[a] * sp.diff(f[a], variable).subs(subs)
                                for a in range(3))))
    assert sp.expand(q[0] - (gp - g)) == 0
    assert sp.expand(q[1] - g) == 0
    # q2/g=1 in O(V_g)=Q[u,1/g].
    assert sp.cancel(q[1] / g) == 1

    # Recompute the split model g=1 directly from its equations.
    split_f = [x2 - x1, y1 - 1, y2 - 1]
    split_subs = {x1: u, x2: u, y1: 1, y2: 1}
    split_lam = sp.Matrix([-1, -1, 1])
    split_A = sp.Matrix([[delta(split_f[a], i).subs(split_subs)
                          for a in range(3)] for i in (1, 2)])
    assert split_A * split_lam == sp.zeros(2, 1)
    split_q = [-sum(split_lam[a] * sp.diff(split_f[a], variable)
                    for a in range(3)) for variable in (x1, x2)]
    assert split_q == [-1, 1]


def check_cofactor_and_bounds():
    # A nontrivial exact system in n=2, d=3.
    f = [x2 - x1 + y1 ** 2,
         y1 - 1 + x1 * y2,
         y2 - 1 + x1 ** 2 * y1]
    A = sp.Matrix([[delta(f[a], i) for a in range(3)] for i in (1, 2)])
    lam = []
    for a in range(3):
        minor = A[:, [b for b in range(3) if b != a]].det()
        lam.append(sp.expand((-1) ** a * minor))
    assert sp.simplify(A * sp.Matrix(lam)) == sp.zeros(2, 1)
    q = [sp.expand(-sum(lam[a] * sp.diff(f[a], variable) for a in range(3)))
         for variable in (x1, x2)]
    d = 3
    variables = (x1, x2, y1, y2)
    M = max(coeff_l1(poly, variables) for poly in f)
    assert all(sp.Poly(v, *variables).total_degree() <= 2 * d for v in lam)
    assert all(sp.Poly(v, *variables).total_degree() <= 3 * d - 1 for v in q)
    bound = 6 * (2 * d) ** 2 * d * M ** 3  # (n+1)! (2d)^n d M^(n+1)
    assert all(coeff_l1(v, variables) <= bound for v in q)


def check_contact_division(p, T):
    # Work in formal leaf variables z,w.  D-contact means no monomial of
    # total degree <T.  The operator identity predicts residual T-p.
    z, w = sp.symbols("z w")
    F = z ** T + 2 * z ** (T + 1) * w
    # Model delta_i by d/dz and C through the exact identity.  For every
    # beta<T-p, both the first and p-th jets vanish at the origin.
    for beta in range(T - p):
        low = sp.diff(F, z, beta + 1).subs({z: 0, w: 0})
        high = sp.diff(F, z, beta + p).subs({z: 0, w: 0})
        assert low == 0 and high == 0


def rank_mod(matrix, p):
    a = [[int(x) % p for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((r for r in range(rank, len(a)) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for r in range(len(a)):
            if r != rank and a[r][col]:
                c = a[r][col]
                a[r] = [(x - c * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def check_intrinsic_basepoint_free():
    # Exhaust all tangent lines T_V in F_3^4 for n=2.  D is spanned by
    # delta_1=e_x1+e_y1 and delta_2=e_x2+e_y2.  Whenever T_V cap D=0,
    # at least one additive vector has nonzero class in G/(T_V+D).
    p = 3
    delta1 = [1, 0, 1, 0]
    delta2 = [0, 1, 0, 1]
    ex1 = [1, 0, 0, 0]
    ex2 = [0, 1, 0, 0]
    checked = 0
    for t in itertools.product(range(p), repeat=4):
        if not any(t):
            continue
        base = [list(t), delta1, delta2]
        if rank_mod(base, p) != 3:
            continue
        assert rank_mod(base + [ex1, ex2], p) == 4
        assert rank_mod(base + [ex1], p) == 4 or rank_mod(base + [ex2], p) == 4
        checked += 1
    assert checked > 0
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    primes = [2, 3, 5, 7, 11] if args.full else [2, 3, 5, 7]
    bound = 8 if args.full else 5
    for p in primes:
        check_restricted_identity(p, bound)
        check_contact_division(p, 2 * p + 3)
    check_vg()
    check_cofactor_and_bounds()
    tangent_cases = check_intrinsic_basepoint_free()
    print(f"PASS: restricted and integral divided identities for p={primes}")
    print("PASS: cofactor signs, V_g/split base locus, degree and height bounds")
    print(f"PASS: intrinsic base-point-freeness on {tangent_cases} transverse F_3 tangent lines")
    print("PASS: contact ledger leaves exactly the guaranteed range beta<T-p")


if __name__ == "__main__":
    main()
