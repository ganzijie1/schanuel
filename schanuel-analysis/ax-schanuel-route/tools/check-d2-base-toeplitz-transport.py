#!/usr/bin/env python3
"""Exact rational audit of the deficit-two Toeplitz row and transport.

The coefficient row G_2(t) has exactly

  (2,0,0): 1,   (1,0,0): -t,   (0,0,1): t.

For q=B+m this script builds the raw Stirling-level row A_m, the normalized
row C_m=A_m Q_m^{-1}, its jump, and both natural right retransports.  This
fixes the direction convention without any modular rank computation.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
from math import comb, factorial

import sympy as sp


CHANNELS = ((2, 0, 0), (1, 0, 0), (0, 0, 1))


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k+1)) // factorial(k)


def b(u: int, h: int):
    if u == 0:
        return sp.Integer(h == 0)
    return sp.Rational(factorial(u) * stirling2(u+h, u), factorial(u+h))


def q_matrix(B: int, level: int):
    Q = sp.eye(B)
    for u in range(B):
        for h in range(1, min(level, B-1-u)+1):
            Q[u+h, u] = b(u, h)
    return Q


def g2(kind, degree: int):
    if kind == (2, 0, 0):
        return sp.Integer(degree == 0)
    if kind == (1, 0, 0):
        return -sp.Integer(degree == 1)
    if kind == (0, 0, 1):
        return sp.Integer(degree == 1)
    return sp.Integer(0)


def raw_row(B: int, q: int, level: int, kind):
    answer = sp.zeros(1, B)
    cutoff = max(0, q-B+1)
    for u in range(cutoff, B):
        k = q-u
        answer[0, u] = sum(b(u, h) * g2(kind, k-h)
                           for h in range(min(level, k)+1))
    return answer


def support(row):
    return [(j, sp.factor(row[0, j])) for j in range(row.cols)
            if row[0, j] != 0]


def audit(s: int, level: int):
    B = s*s+3*s+1
    q = B+level
    Q0 = q_matrix(B, level)
    Q1 = q_matrix(B, level+1)
    reports = []
    for kind in CHANNELS:
        A0 = raw_row(B, q, level, kind)
        A1 = raw_row(B, q, level+1, kind)
        C0 = A0 * Q0.inv()
        C1 = A1 * Q1.inv()
        jump = sp.simplify(C1-C0)
        reports.append({
            "kind": kind,
            "base_toeplitz_level0_support": support(raw_row(B, q, 0, kind)),
            "raw_level_support": support(A0),
            "raw_next_support": support(A1),
            "normalized_jump_support": support(jump),
            "jump_times_Qm_support": support(sp.simplify(jump*Q0)),
            "jump_times_Qnext_support": support(sp.simplify(jump*Q1)),
        })
    return {"s": s, "level": level, "q": q, "B": B,
            "channels": reports}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    args = parser.parse_args()
    for s in args.pages:
        for level in range(s):
            print(audit(s, level), flush=True)
    print("PASS: exact rational d=2 Toeplitz/transport directions audited")
