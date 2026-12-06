#!/usr/bin/env python3
"""Exact finite checks for Note 1846."""

import argparse
from itertools import combinations
from math import comb, exp, factorial, gcd, log

import sympy as sp


def stirling2(n, k):
    return int(sp.functions.combinatorial.numbers.stirling(n, k, kind=2))


def stirling1u(n, k):
    return abs(int(sp.functions.combinatorial.numbers.stirling(n, k, kind=1, signed=True)))


def entry_formula(n, i, j):
    return sum(comb(n, r) * (2 ** r) * stirling2(r, i) * stirling1u(n-r, j)
               for r in range(n+1))


def endpoint_matrix(D, T):
    return sp.Matrix(T, D*D,
        lambda n, s: entry_formula(n, s // D, s % D))


def direct_entry(n, i, j):
    t = sp.symbols('t')
    f = (sp.exp(2*t)-1)**i / factorial(i) * (-sp.log(1-t))**j / factorial(j)
    return int(sp.diff(f, t, n).subs(t, 0))


def tangent_formula(I, J):
    sf = 1
    for h in range(1, I):
        sf *= factorial(h)
    return 2 ** (J*J*comb(I, 2)) * sf ** (J*J-J)


def tangent_matrix(I, J):
    T = I*J
    t = sp.symbols('t')
    fs = [((sp.exp(2*t)-1)**i / factorial(i)) * t**j / factorial(j)
          for i in range(I) for j in range(J)]
    return sp.Matrix(T, T, lambda n, s: sp.diff(fs[s], t, n).subs(t, 0))


def true_rectangle(I, J):
    T = I*J
    return sp.Matrix(T, T, lambda n, s: entry_formula(n, s // J, s % J))


def primitive_max(D, T):
    A = endpoint_matrix(D, T)
    vals = []
    for S in combinations(range(D*D), T):
        z = abs(int(A[:, S].det()))
        if z:
            vals.append(z)
    delta = 0
    for z in vals:
        delta = gcd(delta, z)
    return delta, max(z // delta for z in vals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true",
                        help="also enumerate the slower D=4 maximal minors")
    args = parser.parse_args()
    # Formula (2.2), positivity, integrality, and the numerical form of (2.4).
    for n in range(9):
        for i in range(5):
            for j in range(5):
                z = entry_formula(n, i, j)
                assert z == direct_entry(n, i, j)
                assert z >= 0
                assert z <= factorial(n) * exp(2*i) + 1e-10

    # Exact tangent determinant formula and finite true-log comparison.
    for I in range(1, 5):
        for J in range(1, 4):
            a = abs(int(tangent_matrix(I, J).det()))
            assert a == tangent_formula(I, J)
            b = abs(int(true_rectangle(I, J).det()))
            assert b >= a

    expected = {
        (3, 4): (2, 48),
        (3, 5): (4, 576),
        (3, 6): (8, 14400),
        (3, 7): (32, 270000),
        (3, 8): (1024, 531672),
    }
    if args.extended:
        expected.update({
            (4, 6): (4, 71680),
            (4, 7): (8, 13608960),
            (4, 8): (16, 5122252800),
        })
    for key, want in expected.items():
        got = primitive_max(*key)
        assert got == want, (key, got, want)

    print("PASS: Note 1846 exact Stirling, tangent determinant, and primitive-minor checks")


if __name__ == "__main__":
    main()
