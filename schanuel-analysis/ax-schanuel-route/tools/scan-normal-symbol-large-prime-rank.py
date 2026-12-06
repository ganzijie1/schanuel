#!/usr/bin/env python3
"""Scan the localized maximal-minor ideal of the normal-symbol quotient.

For p>D, B_D is invertible.  Avoiding B_D^{-1}, the rank of
U B_D^{-1}|_high equals rank([B_low; U])-#low.
Thus a rank drop detects that every R-minor lies in p, independently
of the chosen Schur pivot.
"""

from argparse import ArgumentParser
from math import isqrt

from flint import nmod_mat


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for a in range(2, isqrt(n) + 1):
        if sieve[a]:
            sieve[a * a:n + 1:a] = b"\x00" * (((n - a * a) // a) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def tau(D):
    return (D + 2) ** 2 // 4


def lengths(D):
    top = tau(D)
    if D % 2 == 0:
        answer = [top]
        for j in range(1, D // 2 + 1):
            answer.extend([top - j * j] * 2)
    else:
        answer = []
        for j in range((D + 1) // 2):
            answer.extend([top - j * (j + 1)] * 2)
    return answer


def capacity(D, h):
    T = tau(D) - h
    return sum(max(0, width + v - T)
               for v, width in enumerate(lengths(D)))


def packet_size(D, h):
    return (tau(D) - h - 1) // (D + 1)


def first_capacity_depth(D):
    for h in range(tau(D)):
        if capacity(D, h) >= packet_size(D, h):
            return h
    raise AssertionError


def first_generic_full_depth(D, witness_prime=1_000_003):
    for h in range(tau(D)):
        R = packet_size(D, h)
        if R == 0 or capacity(D, h) < R:
            continue
        rank, _, _ = quotient_rank(D, h, witness_prime)
        if rank == R:
            return h
    raise AssertionError


def ceil_two_thirds(D):
    h = 0
    while h ** 3 < D ** 2:
        h += 1
    return h


def columns(D):
    return [(s, k, i)
            for s in range(D + 1)
            for k in range(s + 1)
            for i in range(D - s + 1)]


def falling_mod(q, i, p):
    z = 1
    for a in range(i):
        z = z * (q - a) % p
    return z


def quotient_rank(D, h, p):
    T = tau(D) - h
    R = packet_size(D, h)
    cols = columns(D)
    low = [(q, v)
           for v, width in enumerate(lengths(D))
           for q in range(width)
           if q + v < T]
    rows = []
    for q, v in low:
        rows.append([
            (falling_mod(q, i, p) * pow(k, q - i, p) * pow(s, v, p)) % p
            if q >= i else 0
            for s, k, i in cols
        ])
    base = nmod_mat(rows, p)
    if base.rank() != len(low):
        return None, len(low), len(cols)
    for r in range(1, R + 1):
        rows.append([1 if i == r else 0 for s, k, i in cols])
    return nmod_mat(rows, p).rank() - len(low), len(low), len(cols)


def main():
    ap = ArgumentParser()
    ap.add_argument("--through-D", type=int, default=12)
    ap.add_argument("--prime-bound", type=int, default=200)
    ap.add_argument("--depth", choices=("first-full", "two-thirds"),
                    default="first-full")
    args = ap.parse_args()
    ps = primes_upto(args.prime_bound)
    any_bad = False
    for D in range(3, args.through_D + 1):
        h = (first_generic_full_depth(D) if args.depth == "first-full"
             else ceil_two_thirds(D))
        R = packet_size(D, h)
        bad = []
        singular_B = []
        for p in ps:
            if p <= D:
                continue
            rank, _, n = quotient_rank(D, h, p)
            if rank is None:
                singular_B.append(p)
            elif rank < R:
                bad.append((p, rank))
        any_bad |= bool(bad)
        print(f"D={D:2d} n={n:4d} h={h:2d} R={R:2d} "
              f"bad={bad} unexpected_B_primes={singular_B}")
    print("large-prime rank drop found:", any_bad)


if __name__ == "__main__":
    main()
