#!/usr/bin/env python3
"""Exact maximal-minor gcd for the periodic-Hermite normal-symbol matrix."""

from argparse import ArgumentParser
from math import gcd, lcm

from flint import fmpq_mat, fmpz_mat

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

SCAN = Path(__file__).with_name("scan-normal-symbol-large-prime-rank.py")
spec = spec_from_file_location("scan_normal", SCAN)
scan = module_from_spec(spec)
spec.loader.exec_module(scan)


def falling(q, i):
    z = 1
    for a in range(i):
        z *= q - a
    return z


def reduced_matrix(D, h):
    T = scan.tau(D) - h
    R = scan.packet_size(D, h)
    cols = scan.columns(D)
    mons = [(q, v)
            for v, width in enumerate(scan.lengths(D))
            for q in range(width)]
    B = fmpq_mat([
        [falling(q, i) * (k ** (q - i)) * (s ** v) if q >= i else 0
         for s, k, i in cols]
        for q, v in mons
    ])
    U = fmpq_mat([
        [1 if i == r else 0 for s, k, i in cols]
        for r in range(1, R + 1)
    ])
    C = U * B.inv()
    high = [j for j, (q, v) in enumerate(mons) if q + v >= T]
    return fmpq_mat([[C[r, j] for j in high] for r in range(R)])


def factor(n):
    ans = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            ans.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        ans.append((n, 1))
    return ans


def fitting_data(M, D):
    den = 1
    for i in range(M.nrows()):
        for j in range(M.ncols()):
            den = lcm(den, int(M[i, j].denominator))
    Z = fmpz_mat([
        [int(M[i, j].numerator) * (den // int(M[i, j].denominator))
         for j in range(M.ncols())]
        for i in range(M.nrows())
    ])
    S = Z.snf()
    delta = 1
    for i in range(M.nrows()):
        delta *= abs(int(S[i, i]))
    primitive = delta
    for p, _ in factor(delta):
        if p <= D:
            while primitive % p == 0:
                primitive //= p
    return den, delta, primitive, factor(primitive), S


def main():
    ap = ArgumentParser()
    ap.add_argument("--through-D", type=int, default=7)
    ap.add_argument("--depth", choices=("first-full", "two-thirds"),
                    default="first-full")
    args = ap.parse_args()
    for D in range(3, args.through_D + 1):
        h = (scan.first_generic_full_depth(D)
             if args.depth == "first-full" else scan.ceil_two_thirds(D))
        if scan.packet_size(D, h) == 0:
            print(f"D={D} h={h} R=0 (vacuous)")
            continue
        M = reduced_matrix(D, h)
        den, delta, primitive, factors, S = fitting_data(M, D)
        print(f"D={D} h={h} shape={M.nrows()}x{M.ncols()} "
              f"den={den} maximal_minor_gcd={delta} "
              f"large_prime_part={primitive} factors={factors}")
        print("  Smith diagonal:",
              [int(S[i, i]) for i in range(M.nrows())])


if __name__ == "__main__":
    main()
