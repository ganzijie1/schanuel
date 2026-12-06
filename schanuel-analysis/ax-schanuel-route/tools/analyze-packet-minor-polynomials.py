#!/usr/bin/env python3
"""Compute exact t-polynomials for small cumulative packet minors."""

from __future__ import annotations

import importlib.util
import argparse
import sys
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "packets", HERE / "check-active-transition-packets.py")
assert SPEC is not None and SPEC.loader is not None
PACKETS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PACKETS)

t = sp.symbols("t")


@lru_cache(None)
def stirling2(n, k):
    if k < 0 or k > n:
        return 0
    row = [0] * (k + 1)
    row[0] = 1
    for i in range(1, n + 1):
        new = [0] * (k + 1)
        for j in range(1, min(i, k) + 1):
            new[j] = row[j - 1] + j * row[j]
        row = new
    return row[k]


@lru_cache(None)
def coefficient(kind, deficit, degree):
    a, r, v = kind
    answer = sp.Rational(0)
    for alpha in range(r + 1):
        for ell in range(v, degree + 1):
            beta = degree - r - alpha - ell
            if beta < 0 or deficit != a + r + alpha + beta + 2 * ell:
                continue
            if a == 0 and beta:
                continue
            nb = 1 if beta == 0 else (-1) ** beta * comb(a + beta - 1, beta)
            answer += sp.Rational(
                comb(r, alpha) * 2 ** (r - alpha) * nb
                * factorial(v) * stirling2(ell, v), factorial(ell))
    return answer


def symbol(kind, deficit):
    # The finite symbol has no t-degree above the deficit in this chart.
    return sp.expand(sum(coefficient(kind, deficit, q) * t ** q
                         for q in range(deficit + 1)))


def analyze(s, limit=None, cleared=False):
    decomposition = PACKETS.packets(s)
    cumulative = []
    # Use the first-prime row choices as a deterministic candidate chart.
    for packet_index, (name, packet) in enumerate(decomposition):
        if limit is not None and packet_index >= limit:
            break
        cumulative.extend(packet)
        rows = PACKETS.candidate_minor(cumulative, s, 1000003, 2)
        def entry(kind, d):
            if not cleared:
                return symbol(kind, d)
            D = 2 * s + 1
            return sp.expand(sum(sp.binomial(D, j) * 2 ** j
                                 * symbol(kind, d - j)
                                 for j in range(min(D, d) + 1)))

        M = sp.Matrix([[entry(kind, d) for kind in cumulative]
                       for d in rows])
        det = sp.factor(M.det())
        shifted = sp.Poly(sp.expand(det.subs(t, t + 2)), t)
        shifted_coeffs = shifted.all_coeffs()
        signs = {sp.sign(c) for c in shifted_coeffs if c != 0}
        print({"s": s, "packet": name, "size": len(cumulative),
               "cleared": cleared,
               "rows": rows, "degree": sp.degree(det, t),
               "shift2_one_sign": len(signs) <= 1,
               "factor": str(det)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2])
    parser.add_argument("--limit", type=int)
    parser.add_argument("--cleared", action="store_true")
    args = parser.parse_args()
    for page in args.pages:
        analyze(page, args.limit, args.cleared)
