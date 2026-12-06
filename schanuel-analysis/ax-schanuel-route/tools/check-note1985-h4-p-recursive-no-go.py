#!/usr/bin/env python3
"""Modular low-complexity P-recursive search for the actual endpoint ray.

The sequence is the d=4 theta-Hankel determinant attached to

  f_N(z) = sum_r (-1)^r binom(4N,r)^2
                 (1+r/(114N)) z^r /(62N+1)_r.

Everything below is performed in F_p.  A full-column-rank recurrence matrix
excludes a polynomial-coefficient recurrence in the tested order/degree box
on the stated sample window.  It is deliberately reported as a finite-window
no-go, not as a theorem excluding eventual recurrences of arbitrary size.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

import numpy as np


PRIMES = (1_000_003, 1_000_033)


def det_mod(a: list[list[int]], p: int) -> int:
    a = [row[:] for row in a]
    ans = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j] % p), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            ans = -ans
        v = a[j][j] % p
        ans = ans * v % p
        iv = pow(v, -1, p)
        for i in range(j + 1, len(a)):
            q = a[i][j] * iv % p
            for k in range(j + 1, len(a)):
                a[i][k] = (a[i][k] - q * a[j][k]) % p
    return ans % p


def h4_and_ground(N: int, p: int) -> tuple[int, int]:
    n, D, A = 4 * N, 114 * N, 62 * N + 1
    # w_r=(-1)^r binom(n,r)^2 (1+r/D)/(A)_r.
    w = 1
    moments = [0] * 7
    for r in range(n + 1):
        rp = r % p
        power = 1
        for s in range(7):
            moments[s] = (moments[s] + w * power) % p
            power = power * rp % p
        if r != n:
            num = -(n - r) * (n - r) * (D + r + 1)
            den = (r + 1) * (r + 1) * (D + r) * (A + r)
            w = w * (num % p) % p * pow(den % p, -1, p) % p

    H = det_mod([[moments[i + j] for j in range(4)] for i in range(4)], p)

    # Ground term: Delta(0,1,2,3)^2 product_{r=0}^3 w_r.
    vandermonde_sq = 144  # (1*2*3*1*2*1)^2
    ground = vandermonde_sq % p
    w = 1
    for r in range(4):
        ground = ground * w % p
        num = -(n - r) * (n - r) * (D + r + 1)
        den = (r + 1) * (r + 1) * (D + r) * (A + r)
        w = w * (num % p) % p * pow(den % p, -1, p) % p
    return H, ground


def sequences(max_N: int, p: int) -> tuple[list[int], list[int]]:
    raw = [0] * (max_N + 1)
    normalized = [0] * (max_N + 1)
    for N in range(1, max_N + 1):
        h, g = h4_and_ground(N, p)
        raw[N] = h
        normalized[N] = h * pow(g, -1, p) % p
    return raw, normalized


def recurrence_matrix(
    seq: list[int], start: int, rows: int, order: int, degree: int, p: int
) -> np.ndarray:
    cols = (order + 1) * (degree + 1)
    a = np.empty((rows, cols), dtype=np.int64)
    for ii, N in enumerate(range(start, start + rows)):
        powers = [1]
        for _ in range(degree):
            powers.append(powers[-1] * N % p)
        c = 0
        for j in range(order + 1):
            hj = seq[N + j]
            for d in range(degree + 1):
                a[ii, c] = hj * powers[d] % p
                c += 1
    return a


def rank_mod(a: np.ndarray, p: int) -> int:
    a = a.copy()
    m, n = a.shape
    row = 0
    for col in range(n):
        nz = np.flatnonzero(a[row:, col])
        if nz.size == 0:
            continue
        pivot = row + int(nz[0])
        if pivot != row:
            a[[row, pivot]] = a[[pivot, row]]
        a[row, col:] = a[row, col:] * pow(int(a[row, col]), -1, p) % p
        if row + 1 < m:
            factors = a[row + 1 :, col].copy()
            active = np.flatnonzero(factors)
            if active.size:
                rr = row + 1 + active
                a[rr, col:] = (
                    a[rr, col:] - factors[active, None] * a[row, col:][None, :]
                ) % p
        row += 1
        if row == m:
            break
    return row


@dataclass(frozen=True)
class Box:
    order: int
    degree: int

    @property
    def cols(self) -> int:
        return (self.order + 1) * (self.degree + 1)


def audit_box(seq: list[int], box: Box, start: int, p: int) -> int:
    # Eight surplus equations make a deficient rank much less likely to be a
    # sample-count artefact; any candidate would then need separate validation.
    rows = box.cols + 8
    return rank_mod(
        recurrence_matrix(seq, start, rows, box.order, box.degree, p), p
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=15)
    parser.add_argument("--degree", type=int, default=30)
    parser.add_argument("--late-start", type=int, default=101)
    args = parser.parse_args()
    box = Box(args.order, args.degree)
    max_N = args.late_start + box.cols + 8 + box.order

    print(
        f"box order<={box.order}, degree<={box.degree}; "
        f"unknowns={box.cols}; max_N={max_N}"
    )
    for p in PRIMES:
        raw, normalized = sequences(max_N, p)
        # Sanity checks that catch the two easiest transcription errors.
        assert all(raw[N] != 0 for N in range(1, min(max_N, 30) + 1))
        assert all(normalized[N] * h4_and_ground(N, p)[1] % p == raw[N]
                   for N in range(1, min(max_N, 10) + 1))
        for name, seq in (("raw", raw), ("ground-normalized", normalized)):
            ranks = []
            for start in (1, args.late_start):
                rank = audit_box(seq, box, start, p)
                ranks.append(rank)
            print(f"p={p} {name}: ranks={ranks}/{box.cols}")
            assert ranks == [box.cols, box.cols]
    print("Note 1985 modular P-recursive finite-window audit: PASS")


if __name__ == "__main__":
    main()
